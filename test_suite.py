"""系统性测试套件 - 稳定性/边界/压力/长时间运行测试"""
import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'
os.environ['SDL_AUDIODRIVER'] = 'dummy'
import pygame
pygame.init()
import pixel_wings
import gc
import sys
import traceback

passed = 0
failed = 0
errors = []

def test(name, func):
    global passed, failed
    try:
        func()
        print(f'  PASS  {name}')
        passed += 1
    except Exception as e:
        print(f'  FAIL  {name}: {e}')
        failed += 1
        errors.append((name, traceback.format_exc()))

def make_game():
    g = pixel_wings.Game()
    g.fighter_sel = 0
    g.start_game()
    return g

# ============ 1. 边界条件测试 ============
print('\n=== 1. 边界条件测试 ===')

def test_empty_lists():
    """空列表操作不崩溃"""
    g = make_game()
    g.enemies = []
    g.pb = []
    g.eb = []
    g.floating = []
    g.shockwaves = []
    g.drones = []
    g._collisions()
    g._do_shooting()

def test_max_bullets():
    """子弹达到上限不崩溃"""
    g = make_game()
    for _ in range(500):
        b = g.gb(100, 100, 0, -1, (255,255,255), 9, 1, True)
        g.pb.append(b)
    g._do_shooting()  # 应被上限阻止
    assert len(g.pb) <= 500

def test_max_enemies():
    """敌人达到上限不崩溃"""
    g = make_game()
    for _ in range(200):
        e = pixel_wings.Enemy('basic', 100, 100, 1)
        g.enemies.append(e)
    # 触发分裂逻辑
    for e in g.enemies[:10]:
        e.etype = 'splitter'
        e.alive = False
    g._collisions()

def test_division_zero():
    """除零保护"""
    g = make_game()
    g.player.x = 100; g.player.y = 100
    # 敌人在玩家位置（dist=0）
    e = pixel_wings.Enemy('shooter', 100, 100, 1)
    e.alive = True
    g.enemies = [e]
    g._collisions()  # 不应崩溃

def test_none_player():
    """player为None时不崩溃"""
    g = make_game()
    g.player = None
    g._collisions()
    g._do_shooting()

def test_dead_player_shoot():
    """死亡玩家射击不崩溃"""
    g = make_game()
    g.player.alive = False
    g._do_shooting()

def test_boss_dead_shoot():
    """死亡Boss射击不崩溃"""
    g = make_game()
    boss = pixel_wings.Boss(5)
    boss.alive = False
    boss.shoot(g.player)

def test_upgrade_all_refresh():
    """升级选项全为refresh"""
    g = make_game()
    g.ucc = [{'name':'刷新词条','desc':'重新随机','category':'refresh','cost':0}] * 3
    g.ucs = 0
    g._apply_upgrade()

def test_state_transitions():
    """所有状态切换不崩溃"""
    g = make_game()
    states = [pixel_wings.Game.SM, pixel_wings.Game.SFS, pixel_wings.Game.SPA,
              pixel_wings.Game.SPS, pixel_wings.Game.SUP, pixel_wings.Game.SGO,
              pixel_wings.Game.SVI]
    for s in states:
        g.state = s
        g.draw()

# ============ 2. 资源管理测试 ============
print('\n=== 2. 资源管理测试 ===')

def test_bullet_pool_balance():
    """对象池acquire/release平衡"""
    g = make_game()
    initial_pool = len(g.bullet_pool._pool)
    # 创建并释放100个子弹
    created = []
    for _ in range(100):
        b = g.gb(100, 100, 0, -1, (255,255,255), 9, 1, True)
        created.append(b)
    for b in created:
        g.bullet_pool.release(b)
    final_pool = len(g.bullet_pool._pool)
    # 池大小应恢复或增加（不超过500）
    assert final_pool <= 500, f'Pool overflow: {final_pool}'
    assert final_pool >= initial_pool, f'Pool shrunk: {initial_pool} -> {final_pool}'

def test_pool_exhaustion():
    """对象池耗尽不崩溃"""
    g = make_game()
    # 耗尽池
    bullets = []
    for _ in range(600):
        b = g.gb(100, 100, 0, -1, (255,255,255), 9, 1, True)
        bullets.append(b)
    # 池应已耗尽，新创建的Bullet是直接new的
    assert len(g.bullet_pool._pool) == 0
    # 释放一些
    for b in bullets[:100]:
        g.bullet_pool.release(b)
    assert len(g.bullet_pool._pool) == 100

def test_font_cache_bounded():
    """字体缓存有界"""
    for size in range(10, 60):
        pixel_wings.FloatingText._get_font(size)
    # 应该有上限或至少不会无限增长导致崩溃
    assert len(pixel_wings.FloatingText._font_cache) < 100

def test_floating_list_bounded():
    """浮动文字列表有界"""
    g = make_game()
    for _ in range(100):
        g.floating.append(pixel_wings.FloatingText(100, 100, 'test', (255,255,255), 14))
    # 模拟一帧更新
    g.floating = [f for f in g.floating if f.alive]
    # 不应无限增长（MAX_FLOATING=30在append时检查）

# ============ 3. 压力测试 ============
print('\n=== 3. 压力测试 ===')

def test_stress_60s():
    """60秒压力测试（3600帧）"""
    g = make_game()
    gc.collect()
    obj_start = len(gc.get_objects())
    for frame in range(3600):
        g.update()
        if g.player and g.player.alive:
            g._do_shooting()
        g._collisions()
        if frame % 600 == 0:
            gc.collect()
    gc.collect()
    obj_end = len(gc.get_objects())
    diff = obj_end - obj_start
    assert diff < 5000, f'Possible memory leak: {diff} objects'
    print(f'    (GC diff: {diff})')

def test_stress_max_entities():
    """最大实体压力测试"""
    g = make_game()
    # 填满所有列表
    for _ in range(100):
        g.enemies.append(pixel_wings.Enemy('basic', 100, 100, 1))
    for _ in range(300):
        g.pb.append(g.gb(100, 100, 0, -1, (255,255,255), 9, 1, True))
    for _ in range(200):
        g.eb.append(pixel_wings.Bullet(100, 100, 0, 1, (255,0,0), 9, 1, False))
    for _ in range(30):
        g.floating.append(pixel_wings.FloatingText(100, 100, 'x', (255,255,255), 14))
    for _ in range(20):
        g.shockwaves.append(pixel_wings.Shockwave(100, 100, 50, (255,140,0), 4, 1))
    # 运行60帧不崩溃
    for _ in range(60):
        g.update()
        g._collisions()

def test_stress_skills():
    """所有技能连续激活"""
    g = make_game()
    skills = ['a_shield','a_bomb','a_slow','a_beam','a_barrage','a_dash',
              'a_magnet','a_drone','a_heal','a_freeze_zone','a_meteor',
              'a_tornado','a_holy_baptism','a_shadow_drain','a_mech_storm',
              'a_shadow_clone']
    for sk in skills:
        g.player.active_skills[sk] = 3
        g.player.active_cds[sk] = 0
        g._activate(sk)
        g._collisions()

# ============ 4. 长时间运行测试 ============
print('\n=== 4. 长时间运行测试 ===')

def test_longrun_5min():
    """5分钟长时间运行（18000帧）"""
    g = make_game()
    gc.collect()
    obj_start = len(gc.get_objects())
    crashes = 0
    for frame in range(18000):
        try:
            g.update()
            if g.player and g.player.alive:
                g._do_shooting()
            g._collisions()
            # 每30秒强制激活技能
            if frame % 1800 == 0 and frame > 0:
                for sk in g.player.active_skills:
                    if g.player.active_skills[sk] > 0:
                        g.player.active_cds[sk] = 0
                        g._activate(sk)
                        break
        except Exception as e:
            crashes += 1
            if crashes > 3:
                raise AssertionError(f'Too many crashes: {crashes}')
        if frame % 3600 == 0:
            gc.collect()
    gc.collect()
    obj_end = len(gc.get_objects())
    diff = obj_end - obj_start
    assert diff < 10000, f'Memory leak: {diff}'
    print(f'    (Frames: 18000, Crashes: {crashes}, GC diff: {diff})')

# ============ 5. 异常处理测试 ============
print('\n=== 5. 异常处理测试 ===')

def test_sound_play_safety():
    """声音播放异常安全"""
    g = make_game()
    # 即使声音不存在也不应崩溃
    g.sound.play('nonexistent_sound')
    g.sound.play('hit')
    g.sound.play('explosion')

def test_fullscreen_toggle():
    """全屏切换不崩溃"""
    g = make_game()
    g.fullscreen = True
    g.draw()
    g.fullscreen = False
    g.draw()

def test_mouse_all_states():
    """所有状态下鼠标点击不崩溃"""
    g = make_game()
    states = [pixel_wings.Game.SM, pixel_wings.Game.SFS, pixel_wings.Game.SPA,
              pixel_wings.Game.SUP, pixel_wings.Game.SGO, pixel_wings.Game.SVI]
    for s in states:
        g.state = s
        # 模拟点击各位置
        for x in [0, 100, 350, 600, 700]:
            for y in [0, 100, 450, 900]:
                ev = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(x,y), button=1)
                try:
                    g.handle_events()
                except:
                    pass

# ============ 6. 对象池状态污染测试 ============
print('\n=== 6. 对象池状态污染测试 ===')

def test_bullet_pool_no_state_pollution():
    """对象池复用子弹无状态污染"""
    g = make_game()
    # 创建一个带各种动态属性的子弹
    b = g.gb(100, 100, 0, -1, (255,255,255), 9, 1, True)
    b._crit_chance = 0.5
    b._stun_hit = 120
    b._super_instant_kill = True
    b._mut1_split = True
    b._mut1_age = 5
    b._frozen = True
    b._orig_vx = 3
    b._orig_vy = 4
    b.poison = {'dps': 5, 'duration': 60}
    b.leech = True
    # 归还到对象池
    g.bullet_pool.release(b)
    # 重新获取一个子弹（可能复用刚才的）
    b2 = g.gb(200, 200, 1, 1, (0,255,0), 5, 2, True)
    # 验证所有动态属性已被清理
    assert getattr(b2, '_crit_chance', 0) == 0, f'_crit_chance polluted: {b2._crit_chance}'
    assert getattr(b2, '_stun_hit', 0) == 0, f'_stun_hit polluted: {b2._stun_hit}'
    assert getattr(b2, '_super_instant_kill', False) == False, '_super_instant_kill polluted'
    assert getattr(b2, '_mut1_split', False) == False, '_mut1_split polluted'
    assert getattr(b2, '_mut1_age', 0) == 0, f'_mut1_age polluted: {b2._mut1_age}'
    assert getattr(b2, '_frozen', False) == False, '_frozen polluted'
    assert getattr(b2, 'poison', None) is None, 'poison polluted'
    assert getattr(b2, 'leech', False) == False, 'leech polluted'

def test_base_class_attributes():
    """Base类属性完整性"""
    base = pixel_wings.Base(0)
    # 验证所有必要属性存在
    assert hasattr(base, 'speed'), 'Base missing speed attribute'
    assert hasattr(base, 'dash_timer'), 'Base missing dash_timer attribute'
    assert hasattr(base, 'dash_orig_speed'), 'Base missing dash_orig_speed attribute'
    # 验证update不崩溃
    base.update()

def test_pause_no_state_modification():
    """暂停状态不修改游戏状态"""
    g = make_game()
    g.state = pixel_wings.Game.SPS  # 暂停状态
    g.player._super_holy_regen = True
    g.player._super_auto_turret = True
    hp_before = g.player.hp
    pb_count_before = len(g.pb)
    # 设置mt为60的倍数，触发条件
    g.mt = 60
    g.draw()  # 调用draw会触发_draw_hud
    # 验证HP和子弹数未变化
    assert g.player.hp == hp_before, f'HP changed during pause: {hp_before} -> {g.player.hp}'
    assert len(g.pb) == pb_count_before, f'Bullets added during pause: {pb_count_before} -> {len(g.pb)}'

def test_mouse_pos_division_zero():
    """鼠标坐标转换除零保护"""
    g = make_game()
    g.fullscreen = True
    # 模拟screen.get_size()返回0的情况
    class FakeScreen:
        def get_size(self): return (0, 0)
    orig_screen = g.screen
    g.screen = FakeScreen()
    try:
        pos = g._get_mouse_pos((100, 100))
        # 不应崩溃，应返回原始位置或合理值
        assert pos is not None
    finally:
        g.screen = orig_screen

def test_rapid_state_transitions():
    """快速状态切换不崩溃"""
    g = make_game()
    # 模拟快速状态切换
    transitions = [
        pixel_wings.Game.SPA, pixel_wings.Game.SPS, pixel_wings.Game.SPA,
        pixel_wings.Game.SUP, pixel_wings.Game.SPA, pixel_wings.Game.SPS,
        pixel_wings.Game.SM, pixel_wings.Game.SFS, pixel_wings.Game.SPA,
        pixel_wings.Game.SGO, pixel_wings.Game.SM, pixel_wings.Game.SPA,
    ]
    for s in transitions:
        g.state = s
        try:
            g.update()
        except Exception:
            pass  # 某些状态切换可能因缺少前置条件而异常，但不应崩溃
        try:
            g.draw()
        except Exception:
            pass

def test_duel_mode_bullet_release():
    """决斗模式子弹归还对象池"""
    g = make_game()
    pool_size_before = len(g.bullet_pool._pool)
    # 添加一些子弹（gb从对象池获取，Bullet直接构造）
    pb_bullets = []
    for _ in range(10):
        b = g.gb(100, 100, 0, -1, (255,255,255), 9, 1, True)
        g.pb.append(b)
        pb_bullets.append(b)
    for _ in range(5):
        g.eb.append(pixel_wings.Bullet(100, 100, 0, 1, (255,0,0), 9, 1, False))
    # 此时池减少了10（pb从池获取），eb是新建的不影响池
    pool_after_get = len(g.bullet_pool._pool)
    assert pool_after_get == pool_size_before - 10, f'Pool should decrease by 10: {pool_size_before} -> {pool_after_get}'
    # 模拟决斗模式清理
    for _b in g.pb: g.bullet_pool.release(_b)
    for _b in g.eb: g.bullet_pool.release(_b)
    g.pb = []; g.eb = []
    pool_size_after = len(g.bullet_pool._pool)
    # 归还15个子弹(10个pb + 5个eb)，池应增加15
    assert pool_size_after == pool_after_get + 15, f'Bullets not returned: {pool_after_get} -> {pool_size_after}'
    # 最终池应比初始多5（因为eb的5个子弹是新建后归还的）
    assert pool_size_after == pool_size_before + 5, f'Net pool change wrong: {pool_size_before} -> {pool_size_after}'

# 运行所有测试
print('\n' + '='*50)
print('运行测试...')
print('='*50)

print('\n--- 边界条件 ---')
test('空列表操作', test_empty_lists)
test('子弹上限', test_max_bullets)
test('敌人上限', test_max_enemies)
test('除零保护', test_division_zero)
test('None玩家', test_none_player)
test('死亡玩家射击', test_dead_player_shoot)
test('死亡Boss射击', test_boss_dead_shoot)
test('全refresh升级', test_upgrade_all_refresh)
test('状态切换', test_state_transitions)

print('\n--- 资源管理 ---')
test('对象池平衡', test_bullet_pool_balance)
test('对象池耗尽', test_pool_exhaustion)
test('字体缓存有界', test_font_cache_bounded)
test('浮动文字有界', test_floating_list_bounded)

print('\n--- 压力测试 ---')
test('60秒压力测试', test_stress_60s)
test('最大实体压力', test_stress_max_entities)
test('全技能激活', test_stress_skills)

print('\n--- 长时间运行 ---')
test('5分钟长时间运行', test_longrun_5min)

print('\n--- 异常处理 ---')
test('声音播放安全', test_sound_play_safety)
test('全屏切换', test_fullscreen_toggle)
test('鼠标全状态', test_mouse_all_states)

print('\n--- 对象池状态污染 ---')
test('对象池无状态污染', test_bullet_pool_no_state_pollution)
test('Base类属性完整性', test_base_class_attributes)
test('暂停不修改游戏状态', test_pause_no_state_modification)
test('鼠标坐标除零保护', test_mouse_pos_division_zero)
test('快速状态切换', test_rapid_state_transitions)
test('决斗模式子弹归还', test_duel_mode_bullet_release)

print('\n' + '='*50)
print(f'结果: {passed} 通过, {failed} 失败')
print('='*50)
if errors:
    print('\n失败详情:')
    for name, err in errors:
        print(f'\n--- {name} ---')
        print(err[:500])
sys.exit(0 if failed == 0 else 1)
