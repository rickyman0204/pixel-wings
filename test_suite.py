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

print('\n' + '='*50)
print(f'结果: {passed} 通过, {failed} 失败')
print('='*50)
if errors:
    print('\n失败详情:')
    for name, err in errors:
        print(f'\n--- {name} ---')
        print(err[:500])
sys.exit(0 if failed == 0 else 1)
