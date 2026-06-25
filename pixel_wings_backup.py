"""Pixel Wings - 像素之翼"""
import pygame, random, math, json, os, sys, struct, wave, io
WIDTH, HEIGHT = 700, 900
FPS = 60
BLACK = (0,0,0); WHITE = (255,255,255); DARK_BG = (15,15,25)
NEON_BLUE = (0,180,255); NEON_CYAN = (0,255,230); NEON_PINK = (255,50,150)
NEON_YELLOW = (255,230,0); NEON_GREEN = (50,255,100); NEON_ORANGE = (255,140,0)
NEON_RED = (255,50,50); NEON_PURPLE = (180,50,255); GRAY = (80,80,100)
DARK_GRAY = (40,40,60); GOLD = (255,200,50)
FONT_PATH = None
for _fp in [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf", r"C:\Windows\Fonts\msyhbd.ttc",
            "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc", "/System/Library/Fonts/PingFang.ttc"]:
    if os.path.exists(_fp):
        FONT_PATH = _fp; break
WAVE_NAMES = {
    1:("初始防线","简单的敌机编队"),2:("渐入佳境","敌机数量增加"),3:("射手来袭","新型敌机出现"),
    4:("密集阵型","更多敌机来袭"),5:("BOSS - 铁翼战将","小心BOSS出现了"),6:("快速突击","高速敌机来袭"),
    7:("钢铁洪流","重型敌机出现"),8:("交叉火力","多方向攻击"),9:("暴风前夕","准备迎接挑战"),
    10:("BOSS - 暗影猎手","追踪弹警告"),11:("弹幕风暴","敌机发射更多子弹"),12:("蛇形走位","敌机走Z字"),
    13:("急速冲锋","冲锋型敌机出现"),14:("分裂危机","敌机会分裂"),15:("BOSS - 毁灭者","爆炸子弹危险"),
    16:("狙击战场","精准射击型敌机"),17:("轰炸区域","轰炸型敌机出现"),18:("螺旋攻势","旋转弹幕来袭"),
    19:("传送迷阵","敌机会瞬移"),20:("BOSS - 钢铁巨兽","环形弹幕警告"),21:("护盾先锋","带护盾的敌机"),
    22:("治愈领域","敌机会互相治愈"),23:("全面进攻","所有类型敌机出战"),24:("极限挑战","敌机更加强大"),
    25:("BOSS - 暗影之王","瞬移+追踪弹"),26:("混沌战场","密集弹幕来袭"),27:("钢铁风暴","重型敌机编队"),
    28:("暗影突袭","快速敌机群"),29:("末日前线","最终准备"),30:("BOSS - 毁灭领主","螺旋弹幕"),
    31:("深渊前线","敌机更加强大"),32:("裂缝守卫","特殊敌机出现"),33:("暗能涌动","敌机攻击加速"),
    34:("围攻态势","大量敌机来袭"),35:("BOSS - 终极霸主","自我回复"),36:("黑暗领域","敌机更加狡猾"),
    37:("毁灭之潮","密集攻击"),38:("时空裂隙","瞬移敌机群"),39:("最终防线","坚持住"),
    40:("BOSS - 暗黑帝王","冰冻弹警告"),41:("混沌之源","所有敌机出战"),42:("末日风暴","极限弹幕"),
    43:("暗影军团","精英敌机"),44:("破晓之前","最后的准备"),45:("BOSS - 毁灭之王","高速激光连射"),
    46:("终极试炼","最强敌机编队"),47:("暗影终章","接近终点"),48:("毁灭序曲","最终BOSS前奏"),
    49:("黎明之前","最后的挑战"),50:("BOSS - 终极霸主","全技能BOSS"),
}
PLAYER_SHIP = [[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,0,1,1,1,1,0,0],[0,1,1,0,0,1,1,0],
               [1,1,1,0,0,1,1,1],[1,1,1,1,1,1,1,1],[0,1,0,1,1,0,1,0],[0,0,0,1,1,0,0,0]]
PLAYER_COLORS = [[0,0,0,2,2,0,0,0],[0,0,1,2,2,1,0,0],[0,0,1,3,3,1,0,0],[0,1,1,0,0,1,1,0],
                  [1,3,1,0,0,1,3,1],[1,1,3,1,1,3,1,1],[0,1,0,1,1,0,1,0],[0,0,0,2,2,0,0,0]]
# ==================== 三种战机定义 ====================
FIGHTER_THUNDER_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,1,0,0,1,1,0],
    [1,1,0,0,0,0,1,1],
    [1,1,1,0,0,1,1,1],
    [0,1,0,1,1,0,1,0],
    [1,0,0,1,1,0,0,1]]
FIGHTER_THUNDER_COLORS = [
    [0,0,0,2,2,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,0,1,3,3,1,0,0],
    [0,1,1,0,0,1,1,0],
    [1,3,0,0,0,0,3,1],
    [1,1,3,0,0,3,1,1],
    [0,1,0,2,2,0,1,0],
    [2,0,0,1,1,0,0,2]]
FIGHTER_SHADOW_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,1,1,1,0,0],
    [0,1,1,1,1,1,1,0],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [0,1,0,0,0,0,1,0]]
FIGHTER_SHADOW_COLORS = [
    [0,0,0,2,2,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,0,1,3,3,1,0,0],
    [0,0,1,0,0,1,0,0],
    [0,3,1,0,0,1,3,0],
    [1,1,3,1,1,3,1,1],
    [0,1,0,2,2,0,1,0],
    [0,3,0,0,0,0,3,0]]
FIGHTER_HEAVY_SHIP = [
    [0,0,1,1,1,1,0,0],
    [0,1,1,1,1,1,1,0],
    [0,1,1,1,1,1,1,0],
    [1,1,1,0,0,1,1,1],
    [1,1,1,0,0,1,1,1],
    [1,1,1,1,1,1,1,1],
    [1,0,1,0,0,1,0,1],
    [0,0,0,1,1,0,0,0]]
FIGHTER_HEAVY_COLORS = [
    [0,0,2,1,1,2,0,0],
    [0,1,2,3,3,2,1,0],
    [0,1,3,3,3,3,1,0],
    [1,1,3,0,0,3,1,1],
    [1,3,0,0,0,0,3,1],
    [1,1,3,1,1,3,1,1],
    [2,0,1,0,0,1,0,2],
    [0,0,0,2,2,0,0,0]]
# ==================== 冰霜女皇 ====================
FIGHTER_FROST_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,1,1,2,2,1,1,0],
    [0,1,1,0,0,1,1,0],
    [1,1,0,0,0,0,1,1],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [0,0,1,0,0,1,0,0]]
FIGHTER_FROST_COLORS = [
    [0,0,0,2,2,0,0,0],
    [0,0,1,3,3,1,0,0],
    [0,1,2,3,3,2,1,0],
    [0,1,1,0,0,1,1,0],
    [1,3,0,0,0,0,3,1],
    [1,1,3,1,1,3,1,1],
    [0,1,0,2,2,0,1,0],
    [0,0,2,0,0,2,0,0]]
# ==================== 烈焰战神 ====================
FIGHTER_FIRE_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,1,2,1,1,2,1,0],
    [0,1,1,0,0,1,1,0],
    [1,1,0,0,0,0,1,1],
    [1,1,1,1,1,1,1,1],
    [1,0,1,0,0,1,0,1],
    [0,1,0,0,0,0,1,0]]
FIGHTER_FIRE_COLORS = [
    [0,0,0,3,3,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,2,3,3,2,1,0],
    [0,1,1,0,0,1,1,0],
    [1,3,0,0,0,0,3,1],
    [1,1,3,1,1,3,1,1],
    [2,0,1,0,0,1,0,2],
    [0,3,0,0,0,0,3,0]]
# ==================== 风暴之翼 ====================
FIGHTER_WIND_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,1,1,1,1,1,0],
    [1,1,1,0,0,1,1,1],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [1,0,0,0,0,0,0,1]]
FIGHTER_WIND_COLORS = [
    [0,0,0,2,2,0,0,0],
    [0,0,1,3,3,1,0,0],
    [0,0,1,2,2,1,0,0],
    [0,3,1,1,1,1,3,0],
    [1,3,1,0,0,1,3,1],
    [1,1,3,1,1,3,1,1],
    [0,1,0,2,2,0,1,0],
    [3,0,0,0,0,0,0,3]]
# ==================== 圣光使者 ====================
FIGHTER_HOLY_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,1,1,1,1,1,0],
    [0,1,1,0,0,1,1,0],
    [1,1,1,0,0,1,1,1],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [0,0,0,1,1,0,0,0]]
FIGHTER_HOLY_COLORS = [
    [0,0,0,3,3,0,0,0],
    [0,0,1,3,3,1,0,0],
    [0,1,2,3,3,2,1,0],
    [0,1,1,0,0,1,1,0],
    [1,3,1,0,0,1,3,1],
    [1,1,3,1,1,3,1,1],
    [0,1,0,2,2,0,1,0],
    [0,0,0,2,2,0,0,0]]
# ==================== 暗夜猎手 ====================
FIGHTER_HUNTER_SHIP = [
    [0,0,1,0,0,1,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,1,1,1,0,0],
    [0,1,1,0,0,1,1,0],
    [1,1,1,0,0,1,1,1],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [0,0,0,1,1,0,0,0]]
FIGHTER_HUNTER_COLORS = [
    [0,0,2,0,0,2,0,0],
    [0,0,1,2,2,1,0,0],
    [0,0,1,3,3,1,0,0],
    [0,1,1,0,0,1,1,0],
    [1,3,1,0,0,1,3,1],
    [1,1,3,1,1,3,1,1],
    [0,1,0,2,2,0,1,0],
    [0,0,0,3,3,0,0,0]]
# ==================== 机械战姬 ====================
FIGHTER_MECH_SHIP = [
    [0,1,0,1,1,0,1,0],
    [0,0,1,1,1,1,0,0],
    [0,1,1,2,2,1,1,0],
    [1,1,1,0,0,1,1,1],
    [1,1,1,0,0,1,1,1],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [0,1,0,0,0,0,1,0]]
FIGHTER_MECH_COLORS = [
    [0,2,0,1,1,0,2,0],
    [0,0,1,3,3,1,0,0],
    [0,1,2,3,3,2,1,0],
    [1,1,3,0,0,3,1,1],
    [1,3,0,0,0,0,3,1],
    [1,1,3,1,1,3,1,1],
    [0,2,0,1,1,0,2,0],
    [0,3,0,0,0,0,3,0]]
# ==================== 幻影忍者 ====================
FIGHTER_NINJA_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,1,1,1,0,0],
    [0,0,1,1,1,1,0,0],
    [0,1,1,0,0,1,1,0],
    [0,1,1,0,0,1,1,0],
    [1,1,1,1,1,1,1,1],
    [0,1,0,1,1,0,1,0],
    [1,0,0,1,1,0,0,1]]
FIGHTER_NINJA_COLORS = [
    [0,0,0,2,2,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,0,1,3,3,1,0,0],
    [0,1,1,0,0,1,1,0],
    [0,3,1,0,0,1,3,0],
    [1,1,3,1,1,3,1,1],
    [0,1,0,2,2,0,1,0],
    [2,0,0,3,3,0,0,2]]
FIGHTERS = [
    {
        'name': '雷霆战机',
        'subtitle': 'Thunder Fighter',
        'desc': '高速连射型',
        'detail': '速度+20% 射速+30%',
        'detail2': '大招: 弹幕风暴',
        'ship': FIGHTER_THUNDER_SHIP,
        'colors': FIGHTER_THUNDER_COLORS,
        'color_map': {1: NEON_CYAN, 2: NEON_BLUE, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 2.88, 'shoot_cd': 30,
        'active': {'a_barrage': 3},  # 自带满级弹幕风暴
        'bullet_color': NEON_CYAN,
    },
    {
        'name': '暗影战机',
        'subtitle': 'Shadow Fighter',
        'desc': '穿甲闪避型',
        'detail': '自带穿透 闪避冲刺',
        'detail2': '大招: 暗影冲刺',
        'ship': FIGHTER_SHADOW_SHIP,
        'colors': FIGHTER_SHADOW_COLORS,
        'color_map': {1: NEON_PURPLE, 2: NEON_PINK, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 2.52, 'shoot_cd': 42,
        'active': {'a_dash': 3},
        'passive_upgrades': ['pierce'],
        'bullet_color': NEON_PURPLE,
        'pierce': 1,
    },
    {
        'name': '重装甲机',
        'subtitle': 'Heavy Armor',
        'desc': '重装防御型',
        'detail': '血量x2 护盾防御',
        'detail2': '大招: 能量护盾',
        'ship': FIGHTER_HEAVY_SHIP,
        'colors': FIGHTER_HEAVY_COLORS,
        'color_map': {1: NEON_ORANGE, 2: GOLD, 3: NEON_YELLOW},
        'hp': 4, 'max_hp': 4, 'speed': 1.92, 'shoot_cd': 53,
        'active': {'a_shield': 3},
        'bullet_color': NEON_ORANGE,
    },
    {
        'name': '冰霜女皇',
        'subtitle': 'Frost Queen',
        'desc': '冰冻减速型',
        'detail': '子弹带冰冻 减速敌人',
        'detail2': '大招: 冰冻领域',
        'ship': FIGHTER_FROST_SHIP,
        'colors': FIGHTER_FROST_COLORS,
        'color_map': {1: (100,180,255), 2: (150,220,255), 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 2.4, 'shoot_cd': 38,
        'active': {'a_freeze_zone': 3},
        'passive_upgrades': ['freeze'],
        'bullet_color': (100,200,255),
        'freeze': 1,
    },
    {
        'name': '烈焰战神',
        'subtitle': 'Flame God',
        'desc': '爆炸伤害型',
        'detail': '子弹带爆炸 范围伤害',
        'detail2': '大招: 陨石雨',
        'ship': FIGHTER_FIRE_SHIP,
        'colors': FIGHTER_FIRE_COLORS,
        'color_map': {1: NEON_RED, 2: NEON_ORANGE, 3: NEON_YELLOW},
        'hp': 3, 'max_hp': 3, 'speed': 2.16, 'shoot_cd': 45,
        'active': {'a_meteor': 3},
        'passive_upgrades': ['big_bomb'],
        'bullet_color': NEON_RED,
        'big_bomb': 1,
    },
    {
        'name': '风暴之翼',
        'subtitle': 'Storm Wing',
        'desc': '追踪穿透击退型',
        'detail': '子弹自动追踪 穿透击退',
        'detail2': '大招: 龙卷风',
        'ship': FIGHTER_WIND_SHIP,
        'colors': FIGHTER_WIND_COLORS,
        'color_map': {1: NEON_GREEN, 2: NEON_CYAN, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 2.64, 'shoot_cd': 42,
        'active': {'a_tornado': 3},
        'passive_upgrades': ['homing'],
        'bullet_color': NEON_GREEN,
        'homing': 1,
    },
    {
        'name': '圣光使者',
        'subtitle': 'Holy Light',
        'desc': '治愈辅助型',
        'detail': '回血速度+50% 自带回血',
        'detail2': '大招: 圣光洗礼',
        'ship': FIGHTER_HOLY_SHIP,
        'colors': FIGHTER_HOLY_COLORS,
        'color_map': {1: (255,220,100), 2: (255,255,180), 3: WHITE},
        'hp': 3, 'max_hp': 3, 'speed': 2.28, 'shoot_cd': 39,
        'active': {'a_holy_baptism': 3},
        'bullet_color': (255,230,100),
        'regen_speed': 2, 'regen_amount': 1,
    },
    {
        'name': '暗夜猎手',
        'subtitle': 'Night Hunter',
        'desc': '吸血突击型',
        'detail': '击杀回血 速度极快',
        'detail2': '大招: 暗影吸血',
        'ship': FIGHTER_HUNTER_SHIP,
        'colors': FIGHTER_HUNTER_COLORS,
        'color_map': {1: NEON_PINK, 2: NEON_RED, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 3.0, 'shoot_cd': 33,
        'active': {'a_shadow_drain': 3},
        'passive_upgrades': ['vampire'],
        'bullet_color': NEON_PINK,
        'vampire': 1,
    },
    {
        'name': '机械战姬',
        'subtitle': 'Mech Girl',
        'desc': '僚机支援型',
        'detail': '自带僚机 双倍火力',
        'detail2': '大招: 机甲风暴',
        'ship': FIGHTER_MECH_SHIP,
        'colors': FIGHTER_MECH_COLORS,
        'color_map': {1: (180,180,200), 2: NEON_BLUE, 3: WHITE},
        'hp': 3, 'max_hp': 3, 'speed': 2.1, 'shoot_cd': 36,
        'active': {'a_mech_storm': 3},
        'bullet_color': (180,200,255),
    },
    {
        'name': '幻影忍者',
        'subtitle': 'Phantom Ninja',
        'desc': '分身弹跳型',
        'detail': '子弹弹跳 分身攻击',
        'detail2': '大招: 隐身分身术',
        'ship': FIGHTER_NINJA_SHIP,
        'colors': FIGHTER_NINJA_COLORS,
        'color_map': {1: (200,100,255), 2: NEON_PURPLE, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 2.76, 'shoot_cd': 33,
        'active': {'a_shadow_clone': 3},
        'passive_upgrades': ['bounce'],
        'bullet_color': (200,100,255),
        'bounce': 1,
    },
]
# ==================== 战机定义结束 ====================
def _e(g): return [list(row) for row in g]
ENEMY_BASIC=_e([[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,0,1,1,0,1,1],
                [1,1,1,1,1,1,1,1],[0,1,1,1,1,1,1,0],[0,0,1,0,0,1,0,0],[0,1,0,0,0,0,1,0]])
ENEMY_FAST=_e([[0,0,1,0,0,1,0,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[0,1,0,1,1,0,1,0],
               [0,1,1,1,1,1,1,0],[0,0,1,1,1,1,0,0],[0,0,0,1,1,0,0,0],[0,0,1,0,0,1,0,0]])
ENEMY_TANK=_e([[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,1],[1,0,1,1,1,1,0,1],
               [1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1],[0,1,0,1,1,0,1,0],[0,1,0,0,0,0,1,0]])
ENEMY_SPREAD=_e([[1,0,0,1,1,0,0,1],[0,1,0,1,1,0,1,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],
                 [1,1,0,1,1,0,1,1],[0,1,0,1,1,0,1,0],[0,0,1,0,0,1,0,0],[0,1,0,0,0,0,1,0]])
ENEMY_SHOOTER=_e([[0,0,1,1,1,1,0,0],[0,1,0,1,1,0,1,0],[1,0,1,1,1,1,0,1],[1,1,1,1,1,1,1,1],
                  [0,1,0,1,1,0,1,0],[0,0,1,1,1,1,0,0],[0,0,0,1,1,0,0,0],[0,0,1,0,0,1,0,0]])
ENEMY_ZIGZAG=_e([[0,1,0,0,0,0,1,0],[0,0,1,0,0,1,0,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],
                 [1,1,0,1,1,0,1,1],[0,0,1,0,0,1,0,0],[0,1,0,1,1,0,1,0],[1,0,0,0,0,0,0,1]])
ENEMY_SNIPER=_e([[0,0,0,1,1,0,0,0],[0,0,1,0,0,1,0,0],[0,1,0,1,1,0,1,0],[1,0,1,1,1,1,0,1],
                 [1,0,1,1,1,1,0,1],[0,1,0,1,1,0,1,0],[0,0,1,0,0,1,0,0],[0,0,0,1,1,0,0,0]])
ENEMY_RUSHER=_e([[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,1],
                 [0,0,1,1,1,1,0,0],[0,0,1,0,0,1,0,0],[0,1,0,0,0,0,1,0],[1,0,0,0,0,0,0,1]])
ENEMY_SPLITTER=_e([[0,1,0,0,0,0,1,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,0,1,0,0,1,0,1],
                   [1,0,0,1,1,0,0,1],[0,1,1,0,0,1,1,0],[0,0,1,1,1,1,0,0],[0,1,0,0,0,0,1,0]])
ENEMY_BOMBER=_e([[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,0,1,1,0,1,1],[1,1,1,1,1,1,1,1],
                 [1,0,1,1,1,1,0,1],[0,1,0,1,1,0,1,0],[0,0,1,1,1,1,0,0],[0,0,0,1,1,0,0,0]])
ENEMY_SPIRAL=_e([[0,0,0,1,1,0,0,0],[0,0,1,0,0,1,0,0],[0,1,0,1,1,0,1,0],[1,0,1,0,0,1,0,1],
                 [1,0,1,0,0,1,0,1],[0,1,0,1,1,0,1,0],[0,0,1,0,0,1,0,0],[0,0,0,1,1,0,0,0]])
ENEMY_TELEPORT=_e([[1,0,0,1,1,0,0,1],[0,1,0,1,1,0,1,0],[0,0,0,1,1,0,0,0],[0,1,1,1,1,1,1,0],
                   [0,1,1,1,1,1,1,0],[0,0,0,1,1,0,0,0],[0,1,0,1,1,0,1,0],[1,0,0,1,1,0,0,1]])
ENEMY_SHIELD=_e([[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,1],[1,1,0,1,1,0,1,1],
                 [1,1,0,1,1,0,1,1],[1,1,1,1,1,1,1,1],[0,1,1,0,0,1,1,0],[0,0,1,0,0,1,0,0]])
ENEMY_HEALER=_e([[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,1,0,0,1,1,1],
                 [1,1,1,0,0,1,1,1],[0,1,1,1,1,1,1,0],[0,0,1,1,1,1,0,0],[0,0,0,1,1,0,0,0]])
ENEMY_MIRROR=_e([[0,0,1,0,0,1,0,0],[0,1,0,1,1,0,1,0],[1,0,1,0,0,1,0,1],[0,1,0,1,1,0,1,0],
                 [0,1,0,1,1,0,1,0],[1,0,1,0,0,1,0,1],[0,1,0,1,1,0,1,0],[0,0,1,0,0,1,0,0]])
ENEMY_PARASITE=_e([[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,1,0,1,1,0,1,0],[1,0,1,1,1,1,0,1],
                   [0,1,0,0,0,0,1,0],[0,0,1,1,1,1,0,0],[0,1,0,1,1,0,1,0],[1,0,0,0,0,0,0,1]])
ENEMY_SWARM=_e([[0,0,0,0,0,0,0,0],[0,1,0,0,0,0,1,0],[0,0,1,0,0,1,0,0],[0,0,0,1,1,0,0,0],
                [0,0,0,1,1,0,0,0],[0,0,1,0,0,1,0,0],[0,1,0,0,0,0,1,0],[0,0,0,0,0,0,0,0]])
ENEMY_TURRET=_e([[0,0,0,1,1,0,0,0],[0,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,1],[1,0,1,1,1,1,0,1],
                 [1,0,0,1,1,0,0,1],[1,1,0,0,0,0,1,1],[0,1,1,1,1,1,1,0],[0,0,1,0,0,1,0,0]])
ENEMY_GHOST=_e([[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,1,1,0,0,1,1,0],[0,1,0,1,1,0,1,0],
                [0,1,1,1,1,1,1,0],[0,1,1,1,1,1,1,0],[0,1,0,1,1,0,1,0],[0,0,1,0,0,1,0,0]])
ENEMY_GRAVITY=_e([[0,0,1,1,1,1,0,0],[0,1,0,0,0,0,1,0],[1,0,0,1,1,0,0,1],[1,0,1,0,0,1,0,1],
                  [1,0,1,0,0,1,0,1],[1,0,0,1,1,0,0,1],[0,1,0,0,0,0,1,0],[0,0,1,1,1,1,0,0]])
ENEMY_CARRIER=_e([[0,0,1,1,1,1,0,0],[0,1,1,0,0,1,1,0],[1,1,0,1,1,0,1,1],[1,0,1,1,1,1,0,1],
                  [1,0,1,0,0,1,0,1],[1,1,0,1,1,0,1,1],[0,1,1,0,0,1,1,0],[0,0,1,1,1,1,0,0]])
ENEMY_HACKER=_e([[1,0,1,0,0,1,0,1],[0,1,0,1,1,0,1,0],[1,0,1,1,1,1,0,1],[0,1,1,0,0,1,1,0],
                 [0,1,1,0,0,1,1,0],[1,0,1,1,1,1,0,1],[0,1,0,1,1,0,1,0],[1,0,1,0,0,1,0,1]])
ENEMY_LEECH=_e([[0,0,0,1,1,0,0,0],[0,0,1,1,1,1,0,0],[0,1,0,1,1,0,1,0],[1,1,1,0,0,1,1,1],
                [1,1,1,0,0,1,1,1],[0,1,0,1,1,0,1,0],[0,0,1,1,1,1,0,0],[0,0,0,1,1,0,0,0]])
ENEMY_SPITTER=_e([[0,0,1,0,0,1,0,0],[0,1,0,1,1,0,1,0],[1,0,1,1,1,1,0,1],[0,1,1,0,0,1,1,0],
                  [0,1,1,0,0,1,1,0],[1,0,1,1,1,1,0,1],[0,1,0,1,1,0,1,0],[0,0,1,0,0,1,0,0]])
BOSS_ART=_e([[0,0,1,1,1,1,0,0],[0,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,1],[1,0,1,1,1,1,0,1],
             [1,1,0,1,1,0,1,1],[1,1,1,0,0,1,1,1],[0,1,1,1,1,1,1,0],[0,0,1,1,1,1,0,0]])
# Advanced enemy art (reuse base art)
for _adv_name in ['basic_adv','fast_adv','tank_adv','spread_adv','shooter_adv','zigzag_adv',
    'sniper_adv','rusher_adv','splitter_adv','bomber_adv','spiral_adv','teleport_adv',
    'shield_adv','healer_adv','mirror_adv','parasite_adv','swarm_adv','turret_adv',
    'ghost_adv','gravity_adv']:
    _base = _adv_name.replace('_adv','')
    if _base in dir():
        exec(f"ENEMY_{_adv_name.upper()} = ENEMY_{_base.upper()}")
ENEMY_ART = {'grunt':ENEMY_BASIC,'basic':ENEMY_BASIC,'shooter':ENEMY_SHOOTER,'fast':ENEMY_FAST,'tank':ENEMY_TANK,
    'spread':ENEMY_SPREAD,'zigzag':ENEMY_ZIGZAG,'rusher':ENEMY_RUSHER,'splitter':ENEMY_SPLITTER,
    'sniper':ENEMY_SNIPER,'bomber':ENEMY_BOMBER,'spiral':ENEMY_SPIRAL,'teleport':ENEMY_TELEPORT,
    'shield':ENEMY_SHIELD,'healer':ENEMY_HEALER,'mirror':ENEMY_MIRROR,'parasite':ENEMY_PARASITE,
    'swarm':ENEMY_SWARM,'turret':ENEMY_TURRET,'ghost':ENEMY_GHOST,'gravity':ENEMY_GRAVITY,
    'basic_adv':ENEMY_BASIC,'fast_adv':ENEMY_FAST,'tank_adv':ENEMY_TANK,
    'spread_adv':ENEMY_SPREAD,'shooter_adv':ENEMY_SHOOTER,'zigzag_adv':ENEMY_ZIGZAG,
    'sniper_adv':ENEMY_SNIPER,'rusher_adv':ENEMY_RUSHER,'splitter_adv':ENEMY_SPLITTER,
    'bomber_adv':ENEMY_BOMBER,'spiral_adv':ENEMY_SPIRAL,'teleport_adv':ENEMY_TELEPORT,
    'shield_adv':ENEMY_SHIELD,'healer_adv':ENEMY_HEALER,'mirror_adv':ENEMY_MIRROR,
    'parasite_adv':ENEMY_PARASITE,'swarm_adv':ENEMY_SWARM,'turret_adv':ENEMY_TURRET,
    'ghost_adv':ENEMY_GHOST,'gravity_adv':ENEMY_GRAVITY,
    'carrier':ENEMY_CARRIER,'hacker':ENEMY_HACKER,'leech':ENEMY_LEECH,'spitter':ENEMY_SPITTER}
# ============================================================
# Part 2: Helper Classes
# ============================================================
def draw_pixel_art(surface, grid, x, y, pixel_size=3, color_map=None, alpha=255):
    h = len(grid)
    w = len(grid[0]) if h > 0 else 0
    ox = x - (w * pixel_size) // 2
    oy = y - (h * pixel_size) // 2
    if alpha < 255:
        # Batch all pixels onto one alpha surface for performance
        sw = w * pixel_size
        sh = h * pixel_size
        s = pygame.Surface((sw, sh), pygame.SRCALPHA)
        for row_i, row in enumerate(grid):
            for col_i, val in enumerate(row):
                if val > 0:
                    if color_map and val in color_map:
                        c = color_map[val]
                    else:
                        c = WHITE
                    pygame.draw.rect(s, (*c, alpha), (col_i * pixel_size, row_i * pixel_size, pixel_size, pixel_size))
        surface.blit(s, (ox, oy))
    else:
        for row_i, row in enumerate(grid):
            for col_i, val in enumerate(row):
                if val > 0:
                    if color_map and val in color_map:
                        c = color_map[val]
                    else:
                        c = WHITE
                    pygame.draw.rect(surface, c, (ox + col_i * pixel_size, oy + row_i * pixel_size, pixel_size, pixel_size))
class Particle:
    def __init__(self, x, y, vx, vy, color, life=30, size=3, gravity=0):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.color = color
        self.life = life
        self.max_life = life
        self.size = size
        self.gravity = gravity
        self.alive = True
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravity
        self.life -= 1
        if self.life <= 0:
            self.alive = False
    def draw(self, surface):
        if not self.alive:
            return
        sz = max(1, int(self.size * self.life / self.max_life))
        alpha = max(0, int(255 * self.life / self.max_life))
        if alpha < 30:
            return
        if alpha < 255:
            # 直接在主surface上绘制半透明粒子，避免每帧创建Surface
            c = (self.color[0], self.color[1], self.color[2], alpha)
            pygame.draw.rect(surface, c,
                             (int(self.x - sz // 2), int(self.y - sz // 2), sz, sz))
        else:
            pygame.draw.rect(surface, self.color,
                             (int(self.x - sz // 2), int(self.y - sz // 2), sz, sz))
class ParticleSystem:
    def __init__(self):
        self.particles = []
        self.max_particles = 500  # 粒子上限防止性能崩溃
    def emit(self, x, y, count=10, color=WHITE, speed_range=(1, 4),
             life_range=(15, 40), size=3, gravity=0):
        # 限制粒子数量防止性能问题
        available_slots = self.max_particles - len(self.particles)
        if available_slots <= 0:
            return
        actual_count = min(count, available_slots)
        
        for _ in range(actual_count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(*speed_range)
            life = random.randint(*life_range)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            c = random.choice(color) if isinstance(color, list) else color
            self.particles.append(Particle(x, y, vx, vy, c, life, size, gravity))
    def update(self):
        for p in self.particles:
            p.update()
        self.particles = [p for p in self.particles if p.alive]
    def draw(self, surface):
        for p in self.particles:
            p.draw(surface)
class Star:
    def __init__(self, layer_speed):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.speed = layer_speed
        self.size = random.choice([1, 1, 1, 2, 2, 3])
        brightness = random.randint(120, 255)
        self.color = (brightness, brightness, brightness)
        self.twinkle = random.uniform(0, math.pi * 2)
    def update(self):
        self.y += self.speed
        self.twinkle += 0.05
        if self.y > HEIGHT:
            self.y = random.randint(-10, 0)
            self.x = random.randint(0, WIDTH)
    def draw(self, surface):
        alpha = 180 + int(75 * math.sin(self.twinkle))
        alpha = max(100, min(255, alpha))
        if self.size <= 1:
            if 0 <= int(self.x) < WIDTH and 0 <= int(self.y) < HEIGHT:
                pygame.draw.rect(surface, self.color, (int(self.x), int(self.y), 1, 1))
        else:
            pygame.draw.rect(surface, self.color, (int(self.x), int(self.y), self.size, self.size))
class StarField:
    def __init__(self):
        self.layers = []
        for _ in range(40):
            self.layers.append(Star(random.uniform(0.3, 0.8)))
        for _ in range(25):
            self.layers.append(Star(random.uniform(0.8, 1.2)))
        for _ in range(15):
            self.layers.append(Star(random.uniform(1.5, 2.5)))
    def update(self):
        for s in self.layers:
            s.update()
    def draw(self, surface):
        for s in self.layers:
            s.draw(surface)
class FloatingText:
    _font_cache = {}
    @classmethod
    def _get_font(cls, size):
        if size not in cls._font_cache:
            try:
                cls._font_cache[size] = pygame.font.Font(FONT_PATH, size)
            except Exception:
                cls._font_cache[size] = pygame.font.Font(None, size)
        return cls._font_cache[size]
    def __init__(self, x, y, text, color=WHITE, size=20, duration=40):
        self.x, self.y = x, y
        self.text = text
        self.color = color
        self.size = size
        self.life = duration
        self.max_life = duration
        self.alive = True
        self.font = self._get_font(size)
        self._txt_surf = None  # 预渲染缓存
    def update(self):
        self.y -= 1
        self.life -= 1
        if self.life <= 0:
            self.alive = False
    def draw(self, surface):
        if not self.alive:
            return
        alpha = max(0, int(255 * self.life / self.max_life))
        if self._txt_surf is None:
            self._txt_surf = self.font.render(self.text, True, self.color)
        txt_surf = self._txt_surf
        if alpha < 255:
            txt_surf = self._txt_surf.copy()
            txt_surf.set_alpha(alpha)
        surface.blit(txt_surf, (int(self.x - txt_surf.get_width() // 2), int(self.y)))
class Shockwave:
    def __init__(self, x, y, max_radius=80, color=NEON_ORANGE, speed=4, damage=1):
        self.x, self.y = x, y
        self.radius = 0
        self.max_radius = max_radius
        self.color = color
        self.speed = speed
        self.alive = True
        self.width = 3; self.damage = damage
        self.hit_enemies = set()  # 记录已命中敌人，避免每帧重复伤害
    def update(self):
        self.radius += self.speed
        self.width = max(1, int(3 * (1 - self.radius / self.max_radius)))
        if self.radius >= self.max_radius:
            self.alive = False
    def draw(self, surface):
        if not self.alive:
            return
        alpha = max(0, int(255 * (1 - self.radius / self.max_radius)))
        if alpha > 0:
            size = int(self.radius * 2 + 4)
            # 直接在主surface上绘制半透明圆环，避免每帧创建Surface
            c = (self.color[0], self.color[1], self.color[2], alpha)
            pygame.draw.circle(surface, c, (int(self.x), int(self.y)), int(self.radius), self.width)
    def hit_test(self, ex, ey, ew, eh):
        if not self.alive: return False
        return abs(self.x-ex)<(self.radius+ew//2) and abs(self.y-ey)<(self.radius+eh//2)
class WeatherHazard:
    def __init__(self, kind, x, y, vx, vy, damage=10, life=240, size=10, color=(255,200,80)):
        self.kind=kind; self.x=x; self.y=y; self.vx=vx; self.vy=vy
        self.damage=damage; self.life=life; self.max_life=life; self.size=size; self.color=color; self.alive=True
    def update(self):
        self.x+=self.vx; self.y+=self.vy; self.life-=1
        if self.life<=0 or self.x<-40 or self.x>WIDTH+40 or self.y<-60 or self.y>HEIGHT+60:
            self.alive=False
    def draw(self, surface):
        if not self.alive: return
        alpha=max(0,min(255,int(220*(self.life/self.max_life))))
        cx,cy=int(self.x),int(self.y)
        if self.kind=='meteor':
            r=max(4,self.size)
            pygame.draw.circle(surface,(255,180,60,alpha),(cx,cy),r)
            pygame.draw.circle(surface,(255,240,200,alpha),(cx,cy),max(2,r//2))
            pygame.draw.circle(surface,(255,100,20,alpha//2),(cx,cy),r+3)
        elif self.kind=='acid':
            r=max(2,self.size)
            pygame.draw.circle(surface,(100,255,80,alpha),(cx,cy),r)
            pygame.draw.circle(surface,(50,200,50,alpha//2),(cx,cy),r+2)
            pygame.draw.line(surface,(100,255,80,alpha//2),(cx,cy),(cx-int(self.vx*2),cy-int(self.vy*2)),2)
        elif self.kind=='lightning':
            pts=[(cx,cy)]
            for j in range(5):
                px=pts[-1][0]+random.randint(-8,8)
                py=pts[-1][1]+random.randint(10,25)
                pts.append((px,py))
            if len(pts)>=2:
                pygame.draw.lines(surface,(255,255,100,alpha),False,pts,3)
                pygame.draw.lines(surface,(255,255,255,alpha//2),False,pts,1)
            pygame.draw.circle(surface,(255,255,200,alpha//2),(cx,cy),8)
        elif self.kind=='solar':
            r=max(3,self.size)
            for ring in range(3):
                rr=r+ring*4
                a=max(0,alpha-ring*50)
                pygame.draw.circle(surface,(255,200,255,a),(cx,cy),rr,1)
            pygame.draw.circle(surface,(255,180,255,alpha),(cx,cy),r)
            pygame.draw.circle(surface,(255,240,255,alpha//2),(cx,cy),max(1,r//2))
        else:
            r=max(3,self.size)
            pygame.draw.circle(surface,self.color,(cx,cy),r)
class SoundGenerator:
    def __init__(self, sample_rate=22050):
        self.sample_rate = sample_rate
        self.sounds = {}
        self._generate_all()
        self.generate_music()
    def _make_wave(self, freq, duration, volume=0.3, wave_type='square', fade_out=True):
        samples = int(self.sample_rate * duration)
        data = []
        for i in range(samples):
            t = i / self.sample_rate
            if wave_type == 'square':
                val = volume if math.sin(2 * math.pi * freq * t) >= 0 else -volume
            elif wave_type == 'sine':
                val = volume * math.sin(2 * math.pi * freq * t)
            elif wave_type == 'saw':
                val = volume * (2 * (t * freq % 1) - 1)
            elif wave_type == 'noise':
                val = volume * random.uniform(-1, 1)
            else:
                val = volume * math.sin(2 * math.pi * freq * t)
            if fade_out:
                val *= max(0, 1 - i / samples)
            data.append(int(max(-32767, min(32767, val * 32767))))
        return data
    def _generate_all(self):
        configs = [
            ('shoot',     {'freq': 800, 'duration': 0.08, 'volume': 0.2,  'wave_type': 'square'}),
            ('hit',       {'freq': 400, 'duration': 0.1,  'volume': 0.25, 'wave_type': 'square'}),
            ('explosion', {'freq': 100, 'duration': 0.4,  'volume': 0.3,  'wave_type': 'noise'}),
            ('hurt',      {'freq': 250, 'duration': 0.2,  'volume': 0.25, 'wave_type': 'saw'}),
            ('upgrade',   {'freq': 600, 'duration': 0.15, 'volume': 0.2,  'wave_type': 'sine'}),
            ('boss',      {'freq': 150, 'duration': 0.5,  'volume': 0.3,  'wave_type': 'saw'}),
            ('ultimate',  {'freq': 80,  'duration': 0.8,  'volume': 0.4,  'wave_type': 'saw'}),
            ('laser',     {'freq': 1200, 'duration': 0.3, 'volume': 0.3,  'wave_type': 'sine'}),
            ('emp',       {'freq': 200, 'duration': 0.5,  'volume': 0.35, 'wave_type': 'noise'}),
            ('shield',    {'freq': 500, 'duration': 0.2,  'volume': 0.25, 'wave_type': 'sine'}),
            ('poison',    {'freq': 300, 'duration': 0.3,  'volume': 0.2,  'wave_type': 'saw'}),
            ('freeze_s',  {'freq': 1500, 'duration': 0.4, 'volume': 0.2,  'wave_type': 'sine'}),
            ('fire',      {'freq': 150, 'duration': 0.3,  'volume': 0.3,  'wave_type': 'noise'}),
            ('evo',       {'freq': 400, 'duration': 0.6,  'volume': 0.35, 'wave_type': 'sine'}),
            ('summon',    {'freq': 250, 'duration': 0.4,  'volume': 0.3,  'wave_type': 'square'}),
            ('dash_s',    {'freq': 600, 'duration': 0.15, 'volume': 0.3,  'wave_type': 'saw'}),
            ('bomb_s',    {'freq': 60,  'duration': 0.6,  'volume': 0.4,  'wave_type': 'noise'}),
            ('heal_s',    {'freq': 800, 'duration': 0.3,  'volume': 0.2,  'wave_type': 'sine'}),
            ('drone_s',   {'freq': 350, 'duration': 0.2,  'volume': 0.2,  'wave_type': 'square'}),
            ('storm_s',   {'freq': 100, 'duration': 0.7,  'volume': 0.35, 'wave_type': 'noise'}),
        ]
        for name, params in configs:
            data = self._make_wave(**params)
            buf = io.BytesIO()
            with wave.open(buf, 'wb') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(self.sample_rate)
                wf.writeframes(struct.pack('<' + str(len(data)) + 'h', *data))
            buf.seek(0)
            self.sounds[name] = pygame.mixer.Sound(buf)
    def _make_music_track(self, notes, base_volume=0.25, wave_type='square', bpm=140):
        beat_dur = 60.0 / bpm
        all_data = []
        for freq, beats in notes:
            dur = beat_dur * beats
            samples = int(self.sample_rate * dur)
            for i in range(samples):
                t = i / self.sample_rate
                fade_in = min(1.0, i / max(1, int(self.sample_rate * 0.02)))
                fade_out_pos = max(0, i - samples + int(self.sample_rate * 0.03))
                fade_out = max(0.0, 1.0 - fade_out_pos / max(1, int(self.sample_rate * 0.03)))
                env = fade_in * fade_out if samples > self.sample_rate * 0.05 else 1.0
                if freq <= 0:
                    val = 0
                elif wave_type == 'square':
                    val = base_volume * env if math.sin(2 * math.pi * freq * t) >= 0 else -base_volume * env
                elif wave_type == 'saw':
                    val = base_volume * env * (2 * (t * freq % 1) - 1)
                elif wave_type == 'triangle':
                    val = base_volume * env * (2 * abs(2 * (t * freq % 1) - 1) - 1)
                elif wave_type == 'sine':
                    val = base_volume * env * math.sin(2 * math.pi * freq * t)
                else:
                    val = base_volume * env * math.sin(2 * math.pi * freq * t)
                all_data.append(int(max(-32767, min(32767, val * 32767))))
        buf = io.BytesIO()
        with wave.open(buf, 'wb') as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(self.sample_rate)
            wf.writeframes(struct.pack('<' + str(len(all_data)) + 'h', *all_data))
        buf.seek(0)
        return pygame.mixer.Sound(buf)


    def _make_arpeggio_track(self, notes, base_volume=0.08, wave_type='sine', bpm=140):
        """Create a fast arpeggio pattern"""
        beat_dur = 60.0 / bpm
        all_data = []
        for freq, beats in notes:
            dur = beat_dur * beats
            samples = int(self.sample_rate * dur)
            for i in range(samples):
                t = i / self.sample_rate
                fade_in = min(1.0, i / max(1, int(self.sample_rate * 0.01)))
                fade_out_pos = max(0, i - samples + int(self.sample_rate * 0.02))
                fade_out = max(0.0, 1.0 - fade_out_pos / max(1, int(self.sample_rate * 0.02)))
                env = fade_in * fade_out if samples > self.sample_rate * 0.03 else 1.0
                if freq <= 0:
                    val = 0
                elif wave_type == 'sine':
                    val = base_volume * env * math.sin(2 * math.pi * freq * t)
                elif wave_type == 'triangle':
                    val = base_volume * env * (2 * abs(2 * (t * freq % 1) - 1) - 1)
                elif wave_type == 'square':
                    val = base_volume * env if math.sin(2 * math.pi * freq * t) >= 0 else -base_volume * env
                else:
                    val = base_volume * env * math.sin(2 * math.pi * freq * t)
                all_data.append(int(max(-32767, min(32767, val * 32767))))
        buf = io.BytesIO()
        with wave.open(buf, 'wb') as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(self.sample_rate)
            wf.writeframes(struct.pack('<' + str(len(all_data)) + 'h', *all_data))
        buf.seek(0)
        return pygame.mixer.Sound(buf)
    def generate_music(self):
        try:
            # Chapter 1: Heroic chiptune march - bright & energetic
            ch1_melody = [
                (523,0.75),(0,0.25),(523,0.5),(659,0.5),(784,0.75),(0,0.25),(659,0.5),(523,0.5),
                (587,0.75),(0,0.25),(587,0.5),(698,0.5),(880,0.75),(0,0.25),(784,0.5),(659,0.5),
                (523,0.75),(0,0.25),(659,0.5),(784,0.5),(880,1.0),(0,0.5),(784,0.5),
                (698,0.75),(0,0.25),(659,0.5),(587,0.5),(523,1.0),(0,0.5),(523,0.5),
                (392,0.5),(440,0.5),(523,0.5),(587,0.5),(659,0.75),(0,0.25),(523,0.5),(440,0.5),
                (392,0.75),(0,0.25),(440,0.5),(523,0.5),(587,1.0),(0,0.5),(523,0.5),
                (659,0.5),(587,0.5),(523,0.5),(440,0.5),(392,0.75),(0,0.25),(440,0.5),(523,0.5),
                (587,0.75),(0,0.25),(523,0.5),(440,0.5),(392,1.0),(0,1.0),
            ]
            self.music_ch1 = self._make_music_track(ch1_melody, 0.18, 'square', 145)
            ch1_bass = [
                (131,1),(0,0.5),(131,0.5),(165,1),(0,0.5),(165,0.5),(175,1),(0,0.5),(175,0.5),(131,1),(0,0.5),(131,0.5),
                (165,1),(0,0.5),(165,0.5),(196,1),(0,0.5),(196,0.5),(131,1),(0,0.5),(131,0.5),(165,1),(0,1.5),
            ]
            self.music_ch1_bass = self._make_music_track(ch1_bass, 0.10, 'triangle', 145)

            # Chapter 2: Cyber synthwave - dark electronic pulsing
            ch2_melody = [
                (330,0.5),(0,0.25),(330,0.25),(415,0.5),(330,0.5),(0,0.25),(294,0.25),(330,0.75),(0,0.25),
                (415,0.5),(494,0.5),(466,0.5),(415,0.5),(330,0.5),(0,0.25),(330,0.25),
                (523,0.5),(494,0.5),(415,0.5),(330,0.75),(0,0.25),(370,0.5),(330,0.5),
                (262,0.5),(0,0.25),(262,0.25),(330,0.5),(294,0.5),(0,0.25),(262,0.25),
                (247,0.75),(0,0.25),(294,0.5),(330,0.5),(370,0.5),(415,0.5),
                (415,0.5),(0,0.25),(370,0.25),(330,0.5),(294,0.5),(0,0.25),(262,0.25),
                (330,0.75),(0,0.25),(294,0.5),(262,0.5),(247,0.75),(0,1.25),
            ]
            self.music_ch2 = self._make_music_track(ch2_melody, 0.16, 'saw', 125)
            ch2_bass = [
                (82,1.5),(0,0.5),(82,0.5),(0,0.5),(98,1.5),(0,0.5),(82,0.5),(0,0.5),
                (110,1.5),(0,0.5),(98,0.5),(0,0.5),(82,1.5),(0,0.5),(73,0.5),(0,0.5),
                (65,1.5),(0,0.5),(73,0.5),(0,0.5),(82,1.5),(0,0.5),(98,0.5),(0,0.5),
                (82,1.5),(0,0.5),(73,0.5),(0,0.5),(65,2.0),(0,1.0),
            ]
            self.music_ch2_bass = self._make_music_track(ch2_bass, 0.12, 'triangle', 125)

            # Chapter 3: Bio horror - eerie & unsettling
            ch3_melody = [
                (196,1.0),(0,0.5),(233,0.75),(0,0.25),(196,0.5),(175,0.5),(165,1.0),(0,0.5),
                (196,0.75),(0,0.25),(233,0.5),(220,0.5),(196,1.0),(0,0.5),(165,0.75),(0,0.25),
                (147,0.5),(165,0.5),(175,1.0),(0,0.5),(196,0.75),(0,0.25),(220,0.5),(196,0.5),
                (147,1.0),(0,0.5),(165,0.5),(175,0.5),(196,0.5),(220,0.75),(0,0.25),
                (220,1.0),(0,0.5),(196,0.75),(0,0.25),(175,0.5),(165,0.5),(147,1.0),(0,0.5),
                (131,0.5),(147,0.5),(165,0.5),(175,0.75),(0,0.25),(196,1.0),(0,2.0),
            ]
            self.music_ch3 = self._make_music_track(ch3_melody, 0.14, 'triangle', 95)
            ch3_bass = [
                (65,2.5),(0,1.5),(73,2.5),(0,1.5),(65,2.5),(0,1.5),(55,2.5),(0,1.5),
                (65,2.5),(0,1.5),(73,2.5),(0,1.5),(82,2.5),(0,1.5),(65,2.5),(0,1.5),
            ]
            self.music_ch3_bass = self._make_music_track(ch3_bass, 0.10, 'saw', 95)

            # Boss: Intense fast-paced battle
            boss_melody = [
                (330,0.25),(370,0.25),(392,0.25),(440,0.25),(494,0.25),(440,0.25),(392,0.25),(370,0.25),
                (330,0.25),(370,0.25),(392,0.25),(494,0.25),(523,0.25),(494,0.25),(392,0.25),(370,0.25),
                (294,0.25),(330,0.25),(370,0.25),(392,0.25),(440,0.25),(392,0.25),(370,0.25),(330,0.25),
                (262,0.25),(294,0.25),(330,0.25),(370,0.25),(440,0.5),(0,0.25),(494,0.25),
                (523,0.25),(494,0.25),(440,0.25),(392,0.25),(370,0.25),(392,0.25),(440,0.25),(494,0.25),
                (523,0.25),(587,0.25),(523,0.25),(494,0.25),(440,0.25),(392,0.25),(370,0.25),(330,0.25),
                (294,0.25),(330,0.25),(370,0.25),(392,0.25),(440,0.25),(494,0.25),(523,0.25),(587,0.25),
                (659,0.5),(587,0.25),(523,0.25),(494,0.5),(0,0.5),
            ]
            self.music_boss = self._make_music_track(boss_melody, 0.18, 'saw', 170)
            boss_bass = [
                (110,0.5),(131,0.5),(147,0.5),(110,0.5),(98,0.5),(110,0.5),(131,0.5),(147,0.5),
                (82,0.5),(98,0.5),(110,0.5),(131,0.5),(110,0.5),(131,0.5),(147,0.5),(165,0.5),
                (110,0.5),(131,0.5),(147,0.5),(110,0.5),(98,0.5),(110,0.5),(131,0.5),(147,0.5),
                (82,0.5),(98,0.5),(110,0.5),(131,0.5),(147,0.5),(165,0.5),(196,0.5),(220,0.5),
            ]
            self.music_boss_bass = self._make_music_track(boss_bass, 0.12, 'triangle', 170)


            # Arpeggio tracks for richer sound
            ch1_arp = [
                (523,0.25),(659,0.25),(784,0.25),(659,0.25),(523,0.25),(659,0.25),(784,0.25),(1047,0.25),
                (587,0.25),(698,0.25),(880,0.25),(698,0.25),(587,0.25),(698,0.25),(880,0.25),(1175,0.25),
                (523,0.25),(659,0.25),(880,0.25),(659,0.25),(784,0.25),(659,0.25),(523,0.25),(440,0.25),
                (523,0.25),(587,0.25),(659,0.25),(587,0.25),(523,0.25),(440,0.25),(392,0.25),(440,0.25),
                (523,0.25),(659,0.25),(784,0.25),(659,0.25),(523,0.25),(659,0.25),(784,0.25),(1047,0.25),
                (587,0.25),(698,0.25),(880,0.25),(698,0.25),(587,0.25),(523,0.25),(440,0.25),(392,0.25),
                (523,0.25),(587,0.25),(659,0.25),(784,0.25),(880,0.25),(784,0.25),(659,0.25),(523,0.25),
                (587,0.25),(523,0.25),(440,0.25),(392,0.25),(349,0.25),(392,0.25),(440,0.25),(523,0.25),
            ]
            self.music_ch1_arp = self._make_arpeggio_track(ch1_arp, 0.06, 'sine', 145)

            ch2_arp = [
                (330,0.25),(415,0.25),(523,0.25),(415,0.25),(330,0.25),(415,0.25),(523,0.25),(659,0.25),
                (294,0.25),(370,0.25),(494,0.25),(370,0.25),(294,0.25),(370,0.25),(494,0.25),(587,0.25),
                (262,0.25),(330,0.25),(415,0.25),(330,0.25),(262,0.25),(330,0.25),(415,0.25),(523,0.25),
                (247,0.25),(311,0.25),(370,0.25),(311,0.25),(247,0.25),(311,0.25),(370,0.25),(494,0.25),
                (330,0.25),(415,0.25),(494,0.25),(659,0.25),(494,0.25),(415,0.25),(330,0.25),(415,0.25),
                (294,0.25),(370,0.25),(466,0.25),(587,0.25),(466,0.25),(370,0.25),(294,0.25),(370,0.25),
                (262,0.25),(330,0.25),(415,0.25),(523,0.25),(415,0.25),(330,0.25),(262,0.25),(330,0.25),
                (247,0.25),(311,0.25),(370,0.25),(494,0.25),(370,0.25),(311,0.25),(247,0.25),(0,0.25),
            ]
            self.music_ch2_arp = self._make_arpeggio_track(ch2_arp, 0.05, 'triangle', 125)

            ch3_arp = [
                (196,0.5),(233,0.5),(294,0.5),(233,0.5),(196,0.5),(175,0.5),(165,0.5),(147,0.5),
                (196,0.5),(220,0.5),(262,0.5),(220,0.5),(196,0.5),(165,0.5),(147,0.5),(131,0.5),
                (175,0.5),(196,0.5),(233,0.5),(294,0.5),(233,0.5),(196,0.5),(175,0.5),(165,0.5),
                (147,0.5),(165,0.5),(196,0.5),(220,0.5),(196,0.5),(165,0.5),(147,0.5),(131,0.5),
                (196,0.5),(233,0.5),(262,0.5),(330,0.5),(262,0.5),(233,0.5),(196,0.5),(175,0.5),
                (165,0.5),(196,0.5),(233,0.5),(262,0.5),(233,0.5),(196,0.5),(165,0.5),(147,0.5),
                (131,0.5),(147,0.5),(165,0.5),(196,0.5),(220,0.5),(196,0.5),(165,0.5),(147,0.5),
                (131,0.5),(147,0.5),(165,0.5),(196,0.5),(175,0.5),(147,0.5),(131,0.5),(0,0.5),
            ]
            self.music_ch3_arp = self._make_arpeggio_track(ch3_arp, 0.04, 'sine', 95)

            boss_arp = [
                (330,0.125),(392,0.125),(494,0.125),(659,0.125),(494,0.125),(392,0.125),(330,0.125),(392,0.125),
                (440,0.125),(523,0.125),(659,0.125),(880,0.125),(659,0.125),(523,0.125),(440,0.125),(523,0.125),
                (370,0.125),(440,0.125),(554,0.125),(740,0.125),(554,0.125),(440,0.125),(370,0.125),(440,0.125),
                (330,0.125),(392,0.125),(494,0.125),(659,0.125),(494,0.125),(392,0.125),(330,0.125),(262,0.125),
                (294,0.125),(370,0.125),(494,0.125),(587,0.125),(494,0.125),(370,0.125),(294,0.125),(370,0.125),
                (330,0.125),(415,0.125),(523,0.125),(659,0.125),(523,0.125),(415,0.125),(330,0.125),(415,0.125),
                (392,0.125),(494,0.125),(587,0.125),(784,0.125),(587,0.125),(494,0.125),(392,0.125),(494,0.125),
                (523,0.125),(659,0.125),(784,0.125),(1047,0.125),(784,0.125),(659,0.125),(523,0.125),(0,0.125),
            ]
            self.music_boss_arp = self._make_arpeggio_track(boss_arp, 0.05, 'sine', 170)

            # Weather ambient sounds
            # Enhanced weather ambient sounds with more character
            meteor_notes = []
            for _ in range(6):
                meteor_notes.extend([(60+random.randint(0,40),0.15),(0,0.1),(80+random.randint(0,30),0.2),(40+random.randint(0,20),0.3),(0,0.4)])
            self.weather_meteor_snd = self._make_music_track(meteor_notes, 0.20, 'noise', 50)

            rain_notes = []
            for _ in range(32):
                rain_notes.append((1800+random.randint(0,600),0.05))
                rain_notes.append((2000+random.randint(0,400),0.05))
            self.weather_rain_snd = self._make_music_track(rain_notes, 0.06, 'noise', 300)

            wind_notes = []
            for _ in range(4):
                wind_notes.extend([(100+random.randint(0,60),1.5),(80+random.randint(0,40),1.0),(140+random.randint(0,40),0.8),(60+random.randint(0,40),1.2)])
            self.weather_wind_snd = self._make_music_track(wind_notes, 0.08, 'saw', 30)

            # Acid rain - creepy drizzle with sizzle
            acid_notes = []
            for _ in range(24):
                acid_notes.extend([(3000+random.randint(0,1000),0.08),(2500+random.randint(0,500),0.06),(0,0.04)])
            self.weather_acid_snd = self._make_music_track(acid_notes, 0.07, 'noise', 250)

            # Solar wind - ethereal hum
            self.weather_solar_snd = self._make_music_track(
                [(220,2.0),(262,1.5),(330,2.0),(294,1.5),(220,2.0),(196,1.5),(262,2.0),(330,1.5)]*2,
                0.05, 'sine', 30)

            # Lightning storm - crackling bursts
            lightning_notes = []
            for _ in range(10):
                lightning_notes.extend([(0,0.8+random.random()*0.5),(100,0.05),(2000,0.03),(0,0.1),(50,0.08),(3000,0.02)])
            self.weather_lightning_snd = self._make_music_track(lightning_notes, 0.18, 'noise', 120)

            self.music_channels = {}
            self.current_music = None
            self._weather_snd_channel = None
        except Exception as e:
            print(f"Music generation error: {e}")
            self.music_ch1 = self.music_ch2 = self.music_ch3 = self.music_boss = None
            self.music_ch1_bass = self.music_ch2_bass = self.music_ch3_bass = self.music_boss_bass = None
            self.music_channels = {}; self.current_music = None

    def play_music(self, chapter, is_boss=False):
        try:
            target = 'boss' if is_boss else f'ch{chapter}'
            if self.current_music == target: return
            self._stop_music()
            tracks = {
                'ch1': (getattr(self, 'music_ch1', None), getattr(self, 'music_ch1_bass', None), getattr(self, 'music_ch1_arp', None)),
                'ch2': (getattr(self, 'music_ch2', None), getattr(self, 'music_ch2_bass', None), getattr(self, 'music_ch2_arp', None)),
                'ch3': (getattr(self, 'music_ch3', None), getattr(self, 'music_ch3_bass', None), getattr(self, 'music_ch3_arp', None)),
                'boss': (getattr(self, 'music_boss', None), getattr(self, 'music_boss_bass', None), getattr(self, 'music_boss_arp', None)),
            }
            mel, bass, arp = tracks.get(target, tracks['ch1'])
            if mel:
                ch_m = pygame.mixer.Channel(6)
                ch_m.play(mel, loops=-1)
                ch_m.set_volume(0.25)
                self.music_channels['mel'] = ch_m
            if bass:
                ch_b = pygame.mixer.Channel(7)
                ch_b.play(bass, loops=-1)
                ch_b.set_volume(0.25)
                self.music_channels['bass'] = ch_b
            if arp:
                ch_a = pygame.mixer.Channel(4)
                ch_a.play(arp, loops=-1)
                ch_a.set_volume(0.25)
                self.music_channels['arp'] = ch_a
            self.current_music = target
        except Exception as e:
            print(f"Music play error: {e}")

    def play_weather_sound(self, kind):
        try:
            snd_map = {
                'meteor_shower': self.weather_meteor_snd,
                'acid_rain': getattr(self, 'weather_acid_snd', self.weather_rain_snd),
                'solar_wind': getattr(self, 'weather_solar_snd', self.weather_wind_snd),
                'lightning': getattr(self, 'weather_lightning_snd', self.weather_meteor_snd),
                'rain': self.weather_rain_snd,
                'wind': self.weather_wind_snd,
            }
            snd = snd_map.get(kind, self.weather_wind_snd)
            if snd:
                ch = pygame.mixer.Channel(5)
                if not ch.get_busy():
                    ch.play(snd, loops=-1)
                    ch.set_volume(0.5)
                    self._weather_snd_channel = ch
        except: pass

    def stop_weather_sound(self):
        try:
            if self._weather_snd_channel:
                self._weather_snd_channel.stop()
                self._weather_snd_channel = None
        except: pass

    def _stop_music(self):
        try:
            for ch in self.music_channels.values():
                if ch: ch.stop()
            self.music_channels = {}
            self.current_music = None
        except: pass

    def play(self, name):
        if name in self.sounds:
            self.sounds[name].play()
# ============================================================
# Part 3: Player Class
# ============================================================
class Player:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT - 100
        self.w = 24
        self.h = 24
        self.hp = 2
        self.max_hp = 2
        self.speed = 4.0
        self.shoot_cd = 0
        self.shoot_cd_max = 15
        self.alive = True
        self.invincible = 0
        self.regen_timer = 0
        self.atk_speed = 0
        self.atk = 1
        self.pierce = 0
        self.pierce_count = 0
        self.homing = 0
        self.shield_shot = 0
        self.big_bomb = 0
        self.vampire = 0
        self.freeze = 0
        self.knockback = 0; self.temp_hp = 0
        self.stun = 0
        self.mutation = 0  # 质变词条
        self.bounce = 0
        self.big_shot = 0  # 子弹增大
        self.revive_up = 0
        self.player_hp_up = 0
        self.regen_speed = 1
        self.regen_amount = 1
        self.active_skills = {
            'a_shield': 0, 'a_bomb': 0, 'a_slow': 0,
            'a_beam': 0, 'a_barrage': 0, 'a_dash': 0, 'a_magnet': 0,
            'a_drone': 0, 'a_heal': 0,
            'a_freeze_zone': 0, 'a_meteor': 0,
            'a_tornado': 0, 'a_holy_baptism': 0, 'a_shadow_drain': 0,
            'a_mech_storm': 0, 'a_shadow_clone': 0,
            'a_railgun': 0, 'a_plasma_turret': 0, 'a_toxic_spit': 0, 'a_bio_missile': 0,
            'a_quantum_shield': 0, 'a_emp_pulse': 0, 'a_tactical_drones': 0, 'a_energy_overload': 0,
            'a_time_fold': 0, 'a_magnetic_storm': 0, 'a_antimatter_bomb': 0, 'a_holo_decoy': 0,
            'a_spine_burst': 0, 'a_parasite_spore': 0, 'a_devour_evo': 0, 'a_corrode_zone': 0,
            'a_toxic_bomb': 0, 'a_bio_armor': 0, 'a_hive_spawn': 0, 'a_alien_split': 0,
            'u_orbital_laser': 0, 'u_orbital_bomb': 0, 'u_cyber_storm': 0, 'u_quantum_annihil': 0,
            'u_overclock_barrage': 0, 'u_plasma_array': 0, 'u_time_freeze': 0, 'u_emp_annihil': 0,
            'u_shield_matrix': 0, 'u_fusion_strike': 0,
            'u_hive_summon': 0, 'u_abyss_devour': 0, 'u_bloodvine_frenzy': 0, 'u_spore_storm': 0,
            'u_corrode_rain': 0, 'u_gene_surge': 0, 'u_swarm_tide': 0, 'u_toxin_nova': 0,
            'u_evo_fury': 0, 'u_doomsday_bio': 0,
            'u_chain_storm': 0, 'u_gravity_crush': 0, 'u_plasma_wave': 0, 'u_quantum_split': 0, 'u_time_accel': 0, 'u_emp_field': 0, 'u_drone_swarm': 0, 'u_laser_grid': 0, 'u_shock_pulse': 0, 'u_phase_shift': 0, 'u_fusion_core': 0,
            'u_rift_overload': 0, 'u_quantum_echo': 0, 'u_phase_cannon': 0,
            'u_plague_nexus': 0, 'u_hive_mind': 0, 'u_time_rot': 0, 'u_acid_rain': 0, 'u_spore_burst': 0, 'u_tentacle_grasp': 0, 'u_bio_shield': 0, 'u_venom_cloud': 0, 'u_parasite_bomb': 0, 'u_mutagen_wave': 0, 'u_root_trap': 0, 'u_flesh_golem': 0, 'u_organism_nova': 0,
        }
        self.active_cds = {k: 0 for k in self.active_skills}
        self.fighter_name = ''  # Will be set when selecting fighter
        self.clone_timer = 0; self.holy_baptism_timer = 0; self.holy_baptism_cd = 0; self.magnet_timer = 0; self.bullet_count = 0
        self.dash_timer = 0; self.dash_dir = 1; self.dash_dmg = 0; self.dash_cd_frame = 0
        self.clones = []
        self.drone_timer = 0
        self.drone_count = 0
        self.drone_shoot_cd = 0
        self.clone_count = 0
        self.thunder_proc_chance = 0  # 雷霆战机触发大招概率(%)(质变后从5%开始)
    def update(self, keys):
        dx, dy = 0, 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: dx = -1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx = 1
        if keys[pygame.K_UP] or keys[pygame.K_w]: dy = -1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]: dy = 1
        if dx != 0 and dy != 0:
            dx *= 0.7071; dy *= 0.7071
        self.x += dx * self.speed
        self.y += dy * self.speed
        self.x = max(12, min(WIDTH - 12, self.x))
        self.y = max(60, min(HEIGHT - 58, self.y))
        if self.shoot_cd > 0: self.shoot_cd -= 1
        # Buff timers
        if getattr(self, '_energy_overload_timer', 0) > 0:
            self._energy_overload_timer -= 1
            if self._energy_overload_timer <= 0: self._energy_overload_mult = 1
        if getattr(self, '_time_fold_timer', 0) > 0: self._time_fold_timer -= 1
        if getattr(self, '_bio_armor_timer', 0) > 0:
            self._bio_armor_timer -= 1
            if self._bio_armor_timer <= 0: self._bio_armor_pct = 0
        if getattr(self, '_overclock_timer', 0) > 0:
            self._overclock_timer -= 1
            if self._overclock_timer <= 0: self._overclock_mult = 1
        if getattr(self, '_gene_surge_timer', 0) > 0:
            self._gene_surge_timer -= 1
            if self._gene_surge_timer <= 0:
                self.atk = max(1, self.atk // 3); self.speed = max(1.0, self.speed / 2)
        if getattr(self, '_evo_fury_timer', 0) > 0:
            self._evo_fury_timer -= 1
            if self._evo_fury_timer <= 0:
                self.atk = max(1, self.atk // 2); self.speed = max(1.0, self.speed / 2)
        if self.invincible > 0: self.invincible -= 1
        # 暗影冲刺更新
        if getattr(self, 'dash_timer', 0) > 0:
            self.dash_timer -= 1
            if self.dash_timer <= 0:
                # 冲刺结束，恢复移速
                self.speed = getattr(self, 'dash_orig_speed', self.speed)
                self.dash_timer = 0
        if self.regen_speed > 0 and self.regen_amount > 0:
            self.regen_timer += 1
            interval = max(30, 300 - (self.regen_speed - 1) * 30)
            if self.regen_timer >= interval:
                self.regen_timer = 0
                self.hp = min(self.max_hp, self.hp + self.regen_amount)
        for k in self.active_cds:
            if self.active_cds[k] > 0: self.active_cds[k] -= 1
        if self.clone_timer > 0:
            self.clone_timer -= 1
            if self.clone_timer <= 0 and self.drone_timer <= 0: self.clones = []; self.clone_count = 0
        # Update clone positions to follow player
        if self.clone_count > 0 and self.clone_timer > 0:
            new_clones = []
            half = self.clone_count // 2
            spacing = 35
            for i in range(half):
                new_clones.append((self.x - (i + 1) * spacing, self.y))
            for i in range(half):
                new_clones.append((self.x + (i + 1) * spacing, self.y))
            self.clones = new_clones
        # Old drone system removed - now using Game.drones
    def take_damage(self, dmg=1):
        if self.invincible > 0: return False
        # Mutation super effects: dodge + damage halving
        if getattr(self, 'mutation', 0) >= 3:
            if getattr(self, 'fighter_type', 0) == 1:  # Shadow: 50% dodge
                if random.random() < 0.5:
                    return False
            if getattr(self, 'fighter_type', 0) == 2:  # Heavy: halve damage
                dmg = max(1, (dmg + 1) // 2)
        # Phase shift dodge
        if getattr(self, '_phase_shift_dodge', 0) > 0:
            if random.random() < self._phase_shift_dodge:
                return False
        # Bio shield: halve damage
        if getattr(self, '_bio_shield_active', False):
            dmg = max(1, (dmg + 1) // 2)
        if self.temp_hp > 0: absorbed = min(self.temp_hp, dmg); self.temp_hp -= absorbed; dmg -= absorbed
        if dmg <= 0: return False
        if getattr(self, "damage_reduce_pct", 0) > 0:
            dmg = max(1, int(round(dmg * (1 - self.damage_reduce_pct))))
        if getattr(self, "_bio_armor_pct", 0) > 0:
            dmg = max(1, int(round(dmg * (1 - self._bio_armor_pct))))
        self.hp -= dmg
        self.invincible = 6
        if self.hp <= 0:
            if self.revive_up > 0:
                self.hp = self.max_hp; self.revive_up -= 1; self.invincible = 120
                return False
            self.alive = False
            return True
        return False
    def draw(self, surface):
        ship=getattr(self,'fighter_ship',PLAYER_SHIP)
        cmap=getattr(self,'fighter_color_map',{1:NEON_CYAN,2:NEON_BLUE,3:NEON_GREEN})
        gray_cmap = {1: (120,120,120), 2: (80,80,80), 3: (160,160,160)}
        for cx, cy in self.clones:
            draw_pixel_art(surface, ship, int(cx), int(cy), 3, cmap if self.alive else gray_cmap, alpha=120)
        if not self.alive:
            draw_pixel_art(surface, ship, int(self.x), int(self.y), 3, gray_cmap, alpha=150)
            return
        if self.invincible > 0 and (self.invincible // 4) % 2 == 0: return
        draw_pixel_art(surface, ship, int(self.x), int(self.y), 3, cmap)
# ============================================================
# Part 4: Bullet Class
# ============================================================
class Bullet:
    def __init__(self, x, y, vx, vy, color=NEON_YELLOW, size=4, damage=1, friendly=True):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.color = color; self.size = size; self.damage = damage
        self.friendly = friendly; self.alive = True
        self.pierce = False; self.pierce_count = 0; self.pierce_hits = 0; self.homing = 0; self.target = None
        self.big_bomb = False; self.bounce = False; self.bounce_count = 0
        self.freeze = 0; self.knockback = 0; self.vampire = 0
        self.knockback_px = 0  # 自定义击退像素
        self.explosive = False; self.homing_bullet = False; self.freeze_bullet = False
        self.stun = 0
        self.damage_reduce_pct = 0.0  # 百分比减伤(第二章解锁)
        self.pierce_split = False
        self.meteor = False
        self.frozen = 0; self.target_x = 0; self.target_y = 0
        self.armor_break = 0; self.mark = 0; self.chain = 0; self.gravity_field = 0; self.disintegrate = 0
        self._crit_chance = 0; self._stun_hit = 0; self._big_explode = 0; self._ninja_spin = False
    def update(self, enemies=None):
        if self.homing > 0 and self.friendly and enemies:
            if self.target is None or not getattr(self.target, 'alive', False):
                closest = None; dist = 999999
                for e in enemies:
                    if getattr(e, 'alive', False):
                        d = math.hypot(e.x - self.x, e.y - self.y)
                        if d < dist: dist = d; closest = e
                self.target = closest
            if self.target and getattr(self.target, 'alive', False):
                dx = self.target.x - self.x; dy = self.target.y - self.y
                d = math.hypot(dx, dy)
                if d > 0:
                    strength = 0.02 + self.homing * 0.02
                    self.vx += (dx / d) * strength; self.vy += (dy / d) * strength
                    spd = math.hypot(self.vx, self.vy)
                    if spd > 6: self.vx = self.vx / spd * 6; self.vy = self.vy / spd * 6
        self.x += self.vx; self.y += self.vy
        # Bounce no longer bounces off walls - splits on enemy hit instead
        self.check_bounds()
    def draw(self, surface):
        if not self.alive: return
        sz = self.size
        pygame.draw.rect(surface, self.color,
                         (int(self.x - sz // 2), int(self.y - sz // 2), sz, sz))
    def reset(self, x, y, vx, vy, color=NEON_YELLOW, size=4, damage=1, friendly=True):
        self.x, self.y = x, y; self.vx, self.vy = vx, vy
        self.color = color; self.size = size; self.damage = damage
        self.friendly = friendly; self.alive = True
        self.pierce = False; self.pierce_count = 0; self.pierce_hits = 0; self.homing = 0; self.target = None
        self.big_bomb = False; self.bounce = False; self.bounce_count = 0
        self.freeze = 0; self.knockback = 0; self.vampire = 0
        self.knockback_px = 0  # 自定义击退像素
        self.explosive = False; self.homing_bullet = False; self.freeze_bullet = False
        self.stun = 0
        self.damage_reduce_pct = 0.0  # 百分比减伤(第二章解锁)
        self.pierce_split = False
        self.meteor = False
        self.frozen = 0; self.target_x = 0; self.target_y = 0
        self.armor_break = 0; self.mark = 0; self.chain = 0; self.gravity_field = 0; self.disintegrate = 0
        self.poison = None; self.leech = False  # 清理动态属性，防止状态污染
        return self
    def check_bounds(self):
        margin = 20
        if self.x < -margin or self.x > WIDTH + margin or self.y < -margin or self.y > HEIGHT + margin:
            self.alive = False
# ============================================================
# Part 5: Enemy Class
# ============================================================
class Enemy:
    TYPES = {
        #                       hp   spd   cd    color                  bldmg  cdmg
        'grunt':        {'hp': 1,  'speed': 0.9, 'shoot_cd': 299997, 'color': (200, 200, 200), 'bullet_dmg': 0, 'contact_dmg': 1},
        'basic':        {'hp': 1,  'speed': 0.75, 'shoot_cd': 270,   'color': NEON_RED,         'bullet_dmg': 1, 'contact_dmg': 1},
        'fast':         {'hp': 1,  'speed': 1.75, 'shoot_cd': 210,   'color': NEON_CYAN,        'bullet_dmg': 1, 'contact_dmg': 1},
        'tank':         {'hp': 6,  'speed': 0.4, 'shoot_cd': 180,   'color': NEON_ORANGE,      'bullet_dmg': 2, 'contact_dmg': 2},
        'spread':       {'hp': 3,  'speed': 0.6, 'shoot_cd': 240,   'color': NEON_PINK,        'bullet_dmg': 1, 'contact_dmg': 1},
        'shooter':      {'hp': 3,  'speed': 0.5, 'shoot_cd': 135,   'color': NEON_YELLOW,      'bullet_dmg': 1, 'contact_dmg': 1},
        'zigzag':       {'hp': 2,  'speed': 1.0, 'shoot_cd': 240,   'color': NEON_GREEN,       'bullet_dmg': 1, 'contact_dmg': 1},
        'sniper':       {'hp': 2,  'speed': 0.4, 'shoot_cd': 360,  'color': NEON_PURPLE,      'bullet_dmg': 3, 'contact_dmg': 1},
        'rusher':       {'hp': 2,  'speed': 2.0, 'shoot_cd': 600,  'color': NEON_RED,         'bullet_dmg': 0, 'contact_dmg': 3},
        'splitter':     {'hp': 4,  'speed': 0.5, 'shoot_cd': 300,  'color': NEON_ORANGE,      'bullet_dmg': 1, 'contact_dmg': 1},
        'bomber':       {'hp': 4,  'speed': 0.6, 'shoot_cd': 300,  'color': NEON_RED,         'bullet_dmg': 2, 'contact_dmg': 2},
        'spiral':       {'hp': 3,  'speed': 0.5, 'shoot_cd': 90,   'color': NEON_PURPLE,      'bullet_dmg': 1, 'contact_dmg': 1},
        'teleport':     {'hp': 3,  'speed': 0.75, 'shoot_cd': 240,   'color': NEON_CYAN,        'bullet_dmg': 1, 'contact_dmg': 1},
        'shield':       {'hp': 5,  'speed': 0.5, 'shoot_cd': 210,   'color': NEON_BLUE,        'bullet_dmg': 1, 'contact_dmg': 2},
        'healer':       {'hp': 3,  'speed': 0.4, 'shoot_cd': 360,  'color': NEON_GREEN,       'bullet_dmg': 1, 'contact_dmg': 1},
        'mirror':       {'hp': 3,  'speed': 0.6, 'shoot_cd': 180,   'color': NEON_PINK,        'bullet_dmg': 1, 'contact_dmg': 1},
        'parasite':     {'hp': 2,  'speed': 1.0, 'shoot_cd': 210,   'color': NEON_RED,         'bullet_dmg': 1, 'contact_dmg': 2},
        'swarm':        {'hp': 1,  'speed': 1.25, 'shoot_cd': 600,  'color': NEON_YELLOW,      'bullet_dmg': 0, 'contact_dmg': 1},
        'turret':       {'hp': 5,  'speed': 0.25, 'shoot_cd': 120,   'color': NEON_ORANGE,      'bullet_dmg': 2, 'contact_dmg': 2},
        'ghost':        {'hp': 3,  'speed': 0.75, 'shoot_cd': 180,   'color': GRAY,             'bullet_dmg': 1, 'contact_dmg': 1},
        'gravity':      {'hp': 5,  'speed': 0.3, 'shoot_cd': 240,   'color': NEON_PURPLE,      'bullet_dmg': 1, 'contact_dmg': 2},
        # Advanced enemies
        'basic_adv':    {'hp': 3,  'speed': 1.8, 'shoot_cd': 70,   'color': (255, 100, 100),  'bullet_dmg': 2, 'contact_dmg': 2},
        'fast_adv':     {'hp': 2,  'speed': 4.5, 'shoot_cd': 50,   'color': (0, 200, 255),    'bullet_dmg': 1, 'contact_dmg': 2},
        'tank_adv':     {'hp': 12, 'speed': 1.0, 'shoot_cd': 45,   'color': (255, 180, 0),    'bullet_dmg': 3, 'contact_dmg': 3},
        'spread_adv':   {'hp': 5,  'speed': 1.5, 'shoot_cd': 60,   'color': (255, 100, 200),  'bullet_dmg': 1, 'contact_dmg': 2},
        'shooter_adv':  {'hp': 5,  'speed': 1.2, 'shoot_cd': 35,   'color': (255, 255, 100),  'bullet_dmg': 2, 'contact_dmg': 2},
        'zigzag_adv':   {'hp': 3,  'speed': 2.5, 'shoot_cd': 60,   'color': (100, 255, 150),  'bullet_dmg': 1, 'contact_dmg': 2},
        'sniper_adv':   {'hp': 3,  'speed': 1.0, 'shoot_cd': 100,  'color': (200, 100, 255),  'bullet_dmg': 4, 'contact_dmg': 1},
        'rusher_adv':   {'hp': 4,  'speed': 5.0, 'shoot_cd': 200,  'color': (255, 80, 80),    'bullet_dmg': 0, 'contact_dmg': 4},
        'splitter_adv': {'hp': 8,  'speed': 1.2, 'shoot_cd': 80,   'color': (255, 200, 50),   'bullet_dmg': 2, 'contact_dmg': 2},
        'bomber_adv':   {'hp': 7,  'speed': 1.5, 'shoot_cd': 80,   'color': (255, 60, 60),    'bullet_dmg': 3, 'contact_dmg': 3},
        'spiral_adv':   {'hp': 5,  'speed': 1.3, 'shoot_cd': 20,   'color': (200, 80, 255),   'bullet_dmg': 1, 'contact_dmg': 2},
        'teleport_adv': {'hp': 5,  'speed': 2.0, 'shoot_cd': 60,   'color': (0, 200, 255),    'bullet_dmg': 2, 'contact_dmg': 2},
        'shield_adv':   {'hp': 8,  'speed': 1.2, 'shoot_cd': 50,   'color': (80, 150, 255),   'bullet_dmg': 2, 'contact_dmg': 3},
        'healer_adv':   {'hp': 5,  'speed': 1.0, 'shoot_cd': 80,   'color': (80, 255, 150),   'bullet_dmg': 1, 'contact_dmg': 2},
        'mirror_adv':   {'hp': 5,  'speed': 1.5, 'shoot_cd': 45,   'color': (255, 120, 220),  'bullet_dmg': 2, 'contact_dmg': 2},
        'parasite_adv': {'hp': 3,  'speed': 2.8, 'shoot_cd': 50,   'color': (255, 100, 100),  'bullet_dmg': 2, 'contact_dmg': 3},
        'swarm_adv':    {'hp': 2,  'speed': 3.0, 'shoot_cd': 150,  'color': (255, 255, 80),   'bullet_dmg': 1, 'contact_dmg': 2},
        'turret_adv':   {'hp': 10, 'speed': 0.6, 'shoot_cd': 30,   'color': (255, 180, 50),   'bullet_dmg': 3, 'contact_dmg': 3},
        'ghost_adv':    {'hp': 5,  'speed': 2.0, 'shoot_cd': 45,   'color': (180, 180, 200),  'bullet_dmg': 2, 'contact_dmg': 2},
        'gravity_adv':  {'hp': 10, 'speed': 0.8, 'shoot_cd': 40,   'color': (200, 80, 255),   'bullet_dmg': 2, 'contact_dmg': 3},
        # Special ability enemies
        'iron':       {'hp': 8,  'speed': 0.3, 'shoot_cd': 300,  'color': (150, 150, 150), 'bullet_dmg': 1, 'contact_dmg': 2},  # 减伤: 受到伤害-1
        'immune_fb':  {'hp': 4,  'speed': 0.6, 'shoot_cd': 200,  'color': (100, 200, 255), 'bullet_dmg': 1, 'contact_dmg': 1},  # 免疫冰冻和击退
        'charger':    {'hp': 3,  'speed': 0.5, 'shoot_cd': 500,  'color': (255, 50, 50),   'bullet_dmg': 0, 'contact_dmg': 5},  # 冲刺: 周期性高速冲向玩家
        'barrager':   {'hp': 4,  'speed': 0.2, 'shoot_cd': 600,  'color': (200, 100, 255), 'bullet_dmg': 1, 'contact_dmg': 2},  # 弹幕: 攻速极慢但一次发10枚
        'carrier':    {'hp': 12, 'speed': 0.6, 'shoot_cd': 240,  'color': (120, 200, 255), 'bullet_dmg': 1, 'contact_dmg': 3},
        'hacker':     {'hp': 7,  'speed': 1.0, 'shoot_cd': 120,  'color': (0, 255, 200),   'bullet_dmg': 1, 'contact_dmg': 2},
        'leech':      {'hp': 5,  'speed': 1.4, 'shoot_cd': 150,  'color': (180, 0, 0),     'bullet_dmg': 1, 'contact_dmg': 2},
        'spitter':    {'hp': 6,  'speed': 1.0, 'shoot_cd': 120,  'color': (160, 255, 80),  'bullet_dmg': 1, 'contact_dmg': 2},
    }
    def __init__(self, etype, x, y, wave=1):
        cfg = self.TYPES.get(etype, self.TYPES['basic'])
        self.etype = etype; self.x, self.y = x, y
        self.hp = cfg['hp'] + wave // 3; self.max_hp = self.hp
        self.speed = cfg['speed'] + random.uniform(-0.2, 0.2)
        self.shoot_cd = cfg['shoot_cd']; self.shoot_timer = random.randint(0, self.shoot_cd)
        self.color = cfg['color']; self.w = 24; self.h = 24
        self.bullet_dmg = cfg.get('bullet_dmg', 1); self.contact_dmg = cfg.get('contact_dmg', 1)
        self.alive = True; self.move_timer = 0; self.wave = wave
        self.zigzag_dir = 1; self.zigzag_timer = 0; self.teleport_timer = 120
        self.heal_timer = 0; self.shield_active = (etype in ('shield', 'shield_adv'))
        self.ghost_phase = False; self.ghost_timer = 0
        self.frozen = 0  # Magnet freeze timer
        self.target_x = 0
        self.target_y = 0
        self.grav_radius = 80 if 'gravity' in etype else 0; self.freeze_timer = 0; self.slow_mult = 1.0; self.slow_timer = 0
        self.stun_timer = 0
        self.poison_timer = 0; self.poison_dps = 0; self.poison_tick = 0
        self.turret_angle = random.uniform(0, math.pi * 2)
        self.charge_timer = 0  # charger
        self.armor_break_timer = 0
        self.mark_timer = 0
        self.disintegrate_timer = 0; self.disintegrate_dps = 0
        self.link_partner_id = None; self.link_timer = 0
    def update(self, enemies=None, player=None):
        # Magnet freeze - move to target and stay
        if self.frozen > 0:
            self.frozen -= 1
            # Move towards target position
            dx = self.target_x - self.x
            dy = self.target_y - self.y
            dist = math.hypot(dx, dy)
            if dist > 5:
                self.x += dx / dist * 3
                self.y += dy / dist * 3
            return
        self.move_timer += 1; et = self.etype
        if self.shield_active and et in ('shield', 'shield_adv'): pass
        # Slow effect
        if self.slow_timer > 0:
            self.slow_timer -= 1
            if self.slow_timer <= 0: self.slow_mult = 1.0
        # Stun effect
        if self.stun_timer > 0:
            self.stun_timer -= 1
            return
        # 中毒持续伤害
        if getattr(self, "poison_timer", 0) > 0:
            self.poison_timer -= 1
            self.poison_tick += 1
            if self.poison_tick % 30 == 0:
                self.take_damage(max(1, getattr(self, "poison_dps", 1)))
        if self.freeze_timer > 0:
            self.freeze_timer -= 1
            return
        if getattr(self, 'armor_break_timer', 0) > 0: self.armor_break_timer -= 1
        if getattr(self, 'mark_timer', 0) > 0: self.mark_timer -= 1
        if getattr(self, 'link_timer', 0) > 0:
            self.link_timer -= 1
            if self.link_timer <= 0: self.link_partner_id = None
        if getattr(self, 'disintegrate_timer', 0) > 0:
            self.disintegrate_timer -= 1
            if self.move_timer % 60 == 0:
                r = max(1, int(self.max_hp * max(0.0, getattr(self, 'disintegrate_dps', 0))))
                self.max_hp = max(1, self.max_hp - r)
                if self.hp > self.max_hp: self.hp = self.max_hp
        # Movement
        spd = self.speed * self.slow_mult
        if et in ('grunt', 'basic'): self.y += spd
        elif et == 'fast': self.y += spd
        elif et == 'tank': self.y += spd
        elif et == 'spread': self.y += spd
        elif et == 'shooter': self.y += spd * 0.7
        elif et == 'zigzag':
            self.zigzag_timer += 1
            if self.zigzag_timer >= 30: self.zigzag_dir *= -1; self.zigzag_timer = 0
            self.x += self.zigzag_dir * 2 * self.slow_mult; self.y += spd
        elif et == 'sniper': self.y += spd * 0.5
        elif et == 'rusher': self.speed = min(5, self.speed + 0.01); self.y += spd
        elif et == 'splitter': self.y += spd * 0.9
        elif et == 'bomber': self.y += spd * 0.8
        elif et == 'spiral':
            self.x += math.sin(self.move_timer * 0.06) * 2 * self.slow_mult; self.y += spd * 0.8
        elif et == 'teleport':
            self.y += spd * 0.5; self.teleport_timer -= 1
            if self.teleport_timer <= 0: self.x = random.randint(40, WIDTH - 40); self.teleport_timer = random.randint(80, 160)
        elif et == 'shield': self.y += spd
        elif et == 'healer':
            self.y += spd * 0.5
            if enemies:
                self.heal_timer += 1
                if self.heal_timer >= 60:
                    self.heal_timer = 0
                    for e2 in enemies:
                        if e2 is not self and e2.alive and math.hypot(e2.x - self.x, e2.y - self.y) < 100:
                            e2.hp = min(e2.max_hp, e2.hp + 1)
        elif et == 'mirror': self.y += spd
        elif et == 'parasite': self.y += spd; self.x += math.sin(self.move_timer * 0.08) * 2 * self.slow_mult
        elif et == 'swarm': self.y += spd; self.x += math.sin(self.move_timer * 0.15) * 3 * self.slow_mult
        elif et == 'turret': self.y += spd * 0.3; self.turret_angle += 0.02
        elif et == 'ghost':
            self.y += spd; self.ghost_timer += 1
            if self.ghost_timer >= 120: self.ghost_phase = not self.ghost_phase; self.ghost_timer = 0
        elif et == 'gravity': self.y += spd * 0.5
        # Advanced movement
        elif et == 'basic_adv': self.y += spd
        elif et == 'fast_adv': self.y += spd
        elif et == 'tank_adv': self.y += spd
        elif et == 'spread_adv': self.y += spd * 0.8
        elif et == 'shooter_adv': self.y += spd * 0.7
        elif et == 'zigzag_adv':
            self.zigzag_timer += 1
            if self.zigzag_timer >= 30: self.zigzag_dir *= -1; self.zigzag_timer = 0
            self.x += self.zigzag_dir * 3 * self.slow_mult; self.y += spd
        elif et == 'sniper_adv': self.y += spd * 0.5
        elif et == 'rusher_adv': self.speed = min(6, self.speed + 0.02); self.y += spd
        elif et == 'splitter_adv': self.y += spd * 0.9
        elif et == 'bomber_adv': self.y += spd * 0.8
        elif et == 'spiral_adv':
            self.x += math.sin(self.move_timer * 0.08) * 2.5; self.y += self.speed * 0.8
        elif et == 'teleport_adv':
            self.y += spd * 0.5; self.teleport_timer -= 1
            if self.teleport_timer <= 0: self.x = random.randint(40, WIDTH - 40); self.teleport_timer = random.randint(60, 120)
        elif et == 'shield_adv': self.y += spd
        elif et == 'healer_adv':
            self.y += spd * 0.5
            if enemies:
                self.heal_timer += 1
                if self.heal_timer >= 40:
                    self.heal_timer = 0
                    for e2 in enemies:
                        if e2 is not self and e2.alive and math.hypot(e2.x - self.x, e2.y - self.y) < 150:
                            e2.hp = min(e2.max_hp, e2.hp + 2)
        elif et == 'mirror_adv': self.y += spd
        elif et == 'parasite_adv': self.y += spd; self.x += math.sin(self.move_timer * 0.1) * 3
        elif et == 'swarm_adv': self.y += spd; self.x += math.sin(self.move_timer * 0.2) * 4
        elif et == 'turret_adv': self.y += spd * 0.3; self.turret_angle += 0.03
        elif et == 'ghost_adv':
            self.y += spd; self.ghost_timer += 1
            if self.ghost_timer >= 90: self.ghost_phase = not self.ghost_phase; self.ghost_timer = 0
        elif et == 'gravity_adv': self.y += spd * 0.5
        # Special ability enemy movement
        elif et == 'iron': self.y += spd * 0.5
        elif et == 'immune_fb': self.y += spd
        elif et == 'charger':
            self.charge_timer = getattr(self, 'charge_timer', 0) + 1
            if self.charge_timer >= 180:  # Charge every 3 seconds
                if player is not None:
                    dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                    if d > 0: self.x += dx / d * 8; self.y += dy / d * 8
                self.charge_timer = 0
            else: self.y += spd * 0.3
        elif et == 'barrager': self.y += spd * 0.3
        elif et == 'carrier': self.y += spd * 0.4
        elif et == 'hacker':
            self.x += self.zigzag_dir * 1.5 * self.slow_mult
            self.y += spd * 0.6
        elif et == 'leech':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0: self.x += dx / d * spd * 0.6; self.y += dy / d * spd * 0.6
            else:
                self.y += spd * 0.6
        elif et == 'spitter':
            self.x += self.zigzag_dir * 1.8 * self.slow_mult
            self.y += spd * 0.7
        self.x = max(12, min(WIDTH - 12, self.x))
        if self.y > HEIGHT + 30: self.alive = False
        if self.shoot_timer > 0: self.shoot_timer -= 1
    def shoot(self, player=None):
        bullets = []
        if not self.alive: return bullets
        if self.shoot_timer > 0: return bullets
        self.shoot_timer = self.shoot_cd; spd = 2; et = self.etype
        if et == 'grunt': pass
        elif et == 'basic': bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'fast': bullets.append(Bullet(self.x, self.y + 12, 0, spd + 1, self.color, 9, self.bullet_dmg, False))
        elif et == 'tank': bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'spread':
            for angle in [-0.3, 0, 0.3]:
                bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'shooter':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0: bullets.append(Bullet(self.x, self.y + 12, dx / d * spd * 1.5, dy / d * spd * 1.5, self.color, 9, self.bullet_dmg, False))
        elif et == 'zigzag': bullets.append(Bullet(self.x, self.y + 12, self.zigzag_dir, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'sniper':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0: bullets.append(Bullet(self.x, self.y + 12, dx / d * spd * 2.5, dy / d * spd * 2.5, self.color, 9, self.bullet_dmg, False))
        elif et == 'rusher': pass
        elif et == 'splitter': bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'bomber':
            b = Bullet(self.x, self.y + 12, 0, spd * 0.8, self.color, 9, self.bullet_dmg, False); b.explosive = True; bullets.append(b)
        elif et == 'spiral':
            angle = self.move_timer * 0.1
            bullets.append(Bullet(self.x, self.y + 12, math.cos(angle) * spd, math.sin(angle) * spd + 1, self.color, 9, self.bullet_dmg, False))
        elif et == 'teleport':
            for a in range(4):
                angle = a * math.pi / 2
                bullets.append(Bullet(self.x, self.y + 12, math.cos(angle) * spd, math.sin(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'shield': bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'healer': pass
        elif et == 'mirror':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0: bullets.append(Bullet(self.x, self.y + 12, dx / d * spd, dy / d * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'parasite': bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'swarm': pass
        elif et == 'turret':
            vx = math.cos(self.turret_angle) * spd * 1.5; vy = math.sin(self.turret_angle) * spd * 1.5
            bullets.append(Bullet(self.x, self.y + 12, vx, vy, self.color, 9, self.bullet_dmg, False))
        elif et == 'ghost':
            if not self.ghost_phase: bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'gravity':
            for a in range(6):
                angle = a * math.pi / 3
                bullets.append(Bullet(self.x, self.y + 12, math.cos(angle) * spd, math.sin(angle) * spd, self.color, 9, self.bullet_dmg, False))
        # Advanced enemy shooting
        elif et == 'basic_adv': bullets.append(Bullet(self.x, self.y + 12, 0, spd + 1, self.color, 9, self.bullet_dmg, False))
        elif et == 'fast_adv':
            for offset in [-10, 0, 10]: bullets.append(Bullet(self.x + offset, self.y + 12, 0, spd + 2, self.color, 9, self.bullet_dmg, False))
        elif et == 'tank_adv':
            for angle in [-0.3, 0, 0.3]: bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'spread_adv':
            for angle in [-0.5, -0.25, 0, 0.25, 0.5]: bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'shooter_adv':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0:
                    for offset in [-15, 0, 15]: bullets.append(Bullet(self.x + offset, self.y + 12, dx / d * spd * 2, dy / d * spd * 2, self.color, 9, self.bullet_dmg, False))
        elif et == 'zigzag_adv':
            bullets.append(Bullet(self.x, self.y + 12, self.zigzag_dir * 2, spd, self.color, 9, self.bullet_dmg, False))
            bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'sniper_adv':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0: bullets.append(Bullet(self.x, self.y + 12, dx / d * spd * 3.5, dy / d * spd * 3.5, self.color, 9, self.bullet_dmg, False))
        elif et == 'rusher_adv': pass
        elif et == 'splitter_adv':
            for angle in [-0.2, 0, 0.2]: bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'bomber_adv':
            for a in range(8):
                angle = a * math.pi / 4
                b = Bullet(self.x, self.y + 12, math.cos(angle) * spd, math.sin(angle) * spd, self.color, 9, self.bullet_dmg, False)
                b.explosive = True; bullets.append(b)
        elif et == 'spiral_adv':
            angle = self.move_timer * 0.15
            for i in range(2):
                a = angle + i * math.pi
                bullets.append(Bullet(self.x, self.y + 12, math.cos(a) * spd * 1.2, math.sin(a) * spd * 1.2 + 1, self.color, 9, self.bullet_dmg, False))
        elif et == 'teleport_adv':
            for a in range(6):
                angle = a * math.pi / 3
                bullets.append(Bullet(self.x, self.y + 12, math.cos(angle) * spd * 1.2, math.sin(angle) * spd * 1.2, self.color, 9, self.bullet_dmg, False))
        elif et == 'shield_adv':
            for angle in [-0.3, 0, 0.3]: bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'healer_adv': bullets.append(Bullet(self.x, self.y + 12, 0, spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'mirror_adv':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0:
                    for offset in [-10, 10]: bullets.append(Bullet(self.x + offset, self.y + 12, dx / d * spd * 1.3, dy / d * spd * 1.3, self.color, 9, self.bullet_dmg, False))
        elif et == 'parasite_adv':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0: bullets.append(Bullet(self.x, self.y + 12, dx / d * spd * 1.5, dy / d * spd * 1.5, self.color, 9, self.bullet_dmg, False))
        elif et == 'swarm_adv':
            for angle in [-0.2, 0, 0.2]: bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'turret_adv':
            vx = math.cos(self.turret_angle) * spd * 2; vy = math.sin(self.turret_angle) * spd * 2
            bullets.append(Bullet(self.x, self.y + 12, vx, vy, self.color, 9, self.bullet_dmg, False))
            vx2 = math.cos(self.turret_angle + math.pi) * spd * 2; vy2 = math.sin(self.turret_angle + math.pi) * spd * 2
            bullets.append(Bullet(self.x, self.y + 12, vx2, vy2, self.color, 9, self.bullet_dmg, False))
        elif et == 'ghost_adv':
            if not self.ghost_phase:
                for angle in [-0.2, 0, 0.2]: bullets.append(Bullet(self.x, self.y + 12, math.sin(angle) * spd, math.cos(angle) * spd, self.color, 9, self.bullet_dmg, False))
        elif et == 'gravity_adv':
            for a in range(8):
                angle = a * math.pi / 4
                bullets.append(Bullet(self.x, self.y + 12, math.cos(angle) * spd * 1.3, math.sin(angle) * spd * 1.3, self.color, 9, self.bullet_dmg, False))
        elif et == 'barrager':
            for i in range(10):
                angle = i * (math.pi / 5)
                vx = math.cos(angle) * spd; vy = math.sin(angle) * spd + 1
                bullets.append(Bullet(self.x, self.y + 12, vx, vy, self.color, 7, self.bullet_dmg, False))
        elif et == 'carrier':
            bullets.append(Bullet(self.x, self.y + 12, 0, spd * 0.6, self.color, 9, self.bullet_dmg, False))
        elif et == 'hacker':
            bullets.append(Bullet(self.x, self.y + 12, 0, spd + 1, (0,255,200), 9, self.bullet_dmg, False))
        elif et == 'leech':
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0:
                    b = Bullet(self.x, self.y + 12, dx / d * spd, dy / d * spd, (180,0,0), 9, self.bullet_dmg, False)
                    b.leech = True
                    bullets.append(b)
        elif et == 'spitter':
            b = Bullet(self.x, self.y + 12, 0, spd + 1, (160,255,80), 9, self.bullet_dmg, False)
            b.poison = {'dps': 1, 'duration': 120}
            bullets.append(b)
        return bullets
    def take_damage(self, dmg=1):
        if 'ghost' in self.etype and self.ghost_phase: return False
        if self.shield_active: self.shield_active = False; return False
        if self.etype == 'iron': dmg = max(1, dmg - 1)
        self.hp -= dmg
        if getattr(self, 'link_partner_id', None) is not None and getattr(self, 'link_timer', 0) > 0:
            lp = {1:0.5, 2:0.7, 3:1.0}.get(getattr(self, '_link_level', 1), 0.5)
            sh = max(1, int(dmg * lp))
            for oe in getattr(self, '_link_ref', []):
                if id(oe) == self.link_partner_id and oe.alive:
                    oe.hp -= sh
                    if oe.hp <= 0: oe.alive = False
                    break
        if self.hp <= 0: self.alive = False; return True
        return False
    def draw(self, surface):
        if not self.alive: return
        alpha = 80 if ('ghost' in self.etype and self.ghost_phase) else 255
        art = ENEMY_ART.get(self.etype, ENEMY_BASIC)
        draw_pixel_art(surface, art, int(self.x), int(self.y), 3, {1: self.color, 2: WHITE, 3: NEON_YELLOW}, alpha=alpha)
        if self.shield_active:
            # 预创建Surface避免每帧创建
            if not hasattr(self, '_shield_surf'):
                self._shield_surf = pygame.Surface((30, 30), pygame.SRCALPHA)
                pygame.draw.circle(self._shield_surf, (*NEON_BLUE, 100), (15, 15), 15, 2)
            surface.blit(self._shield_surf, (int(self.x - 15), int(self.y - 15)))
        if 'gravity' in self.etype and self.grav_radius > 0:
            # 预创建Surface避免每帧创建
            if not hasattr(self, '_grav_surf'):
                self._grav_surf = pygame.Surface((self.grav_radius * 2, self.grav_radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(self._grav_surf, (*NEON_PURPLE, 30), (self.grav_radius, self.grav_radius), self.grav_radius, 1)
            surface.blit(self._grav_surf, (int(self.x - self.grav_radius), int(self.y - self.grav_radius)))
        # 减速视觉特效：蓝色冰霜光环 + 颜色偏蓝
        if getattr(self, 'slow_timer', 0) > 0:
            radius = max(14, int(self.h * 1.2))
            if not hasattr(self, '_slow_surf') or getattr(self, '_slow_r', 0) != radius:
                self._slow_surf = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
                pygame.draw.circle(self._slow_surf, (100,180,255,90), (radius, radius), radius, 2)
                self._slow_r = radius
            surface.blit(self._slow_surf, (int(self.x - radius), int(self.y - radius)))
            if getattr(self, 'move_timer', 0) % 12 < 6:
                draw_pixel_art(surface, art, int(self.x), int(self.y), 3, {1: NEON_BLUE, 2: (200,230,255), 3: WHITE}, alpha=210)
        # 中毒视觉特效: 绿色脉冲
        if getattr(self, "poison_timer", 0) > 0 and getattr(self, "move_timer", 0) % 12 < 6:
            draw_pixel_art(surface, art, int(self.x), int(self.y), 3, {1: (0,200,80), 2: (180,255,120), 3: WHITE}, alpha=200)
        if getattr(self, 'armor_break_timer', 0) > 0 and self.move_timer % 8 < 4:
            draw_pixel_art(surface, art, int(self.x), int(self.y), 3, {1: (255,170,60), 2: (255,220,120), 3: WHITE}, alpha=210)
        if getattr(self, 'mark_timer', 0) > 0:
            pygame.draw.circle(surface, (255,220,40), (int(self.x), int(self.y-14)), 5, 1)
        if getattr(self, 'disintegrate_timer', 0) > 0 and self.move_timer % 6 < 3:
            draw_pixel_art(surface, art, int(self.x), int(self.y), 3, {1: (160,80,220), 2: (210,160,255), 3: WHITE}, alpha=200)
        if self.hp < self.max_hp:
            bw = 20; bx = int(self.x - bw // 2); by = int(self.y - 18)
            pygame.draw.rect(surface, DARK_GRAY, (bx, by, bw, 4))
            pygame.draw.rect(surface, NEON_GREEN, (bx, by, int(bw * max(0, self.hp / self.max_hp)), 4))
class BulletPool:
    def __init__(self, prealloc=200):
        self._pool = [Bullet(0,0,0,0) for _ in range(prealloc)]
    def get(self, x, y, vx, vy, color=NEON_YELLOW, size=4, damage=1, friendly=True):
        if self._pool:
            return self._pool.pop().reset(x, y, vx, vy, color, size, damage, friendly)
        return Bullet(x, y, vx, vy, color, size, damage, friendly)
    def release(self, bullet):
        if len(self._pool) < 500:
            self._pool.append(bullet)
BOSS_CONFIGS = {
    5:  {'name': '铁翼战将', 'hp': 23,  'phases': 2, 'color': NEON_RED,    'speed': 1.5, 'size': 40},
    10: {'name': '暗影猎手', 'hp': 69,  'phases': 2, 'color': NEON_PURPLE, 'speed': 2.0, 'size': 42},
    15: {'name': '毁灭者',       'hp': 115,  'phases': 2, 'color': NEON_ORANGE, 'speed': 1.2, 'size': 44},
    20: {'name': '钢铁巨兽', 'hp': 140, 'phases': 2, 'color': GRAY,        'speed': 1.0, 'size': 46},
    25: {'name': '暗影之王', 'hp': 103, 'phases': 2, 'color': NEON_PINK,   'speed': 2.5, 'size': 48},
    30: {'name': '毁灭领主', 'hp': 126, 'phases': 2, 'color': NEON_RED,    'speed': 1.5, 'size': 50},
    35: {'name': '终极霸主', 'hp': 1000, 'phases': 2, 'color': NEON_CYAN,   'speed': 2.0, 'size': 52},
    40: {'name': '暗黑帝王', 'hp': 173, 'phases': 2, 'color': NEON_PURPLE, 'speed': 1.8, 'size': 54},
    45: {'name': '毁灭之王', 'hp': 196, 'phases': 2, 'color': NEON_ORANGE, 'speed': 2.2, 'size': 56},
    50: {'name': '终极霸主', 'hp': 5000, 'phases': 2, 'color': GOLD,        'speed': 2.5, 'size': 62},
    70: {'name': '钢铁审判者', 'hp': 5000, 'phases': 2, 'color': NEON_RED, 'speed': 2.0, 'size': 64},
    100: {'name': '暗黑霸主', 'hp': 5000, 'phases': 2, 'color': NEON_PURPLE, 'speed': 2.2, 'size': 66},
    120: {'name': '星舰毁灭者', 'hp': 30000, 'phases': 2, 'color': NEON_CYAN, 'speed': 2.0, 'size': 68},
    150: {'name': '终焉之王', 'hp': 100000, 'phases': 2, 'color': GOLD, 'speed': 2.5, 'size': 72},
}
class Boss:
    def __init__(self, wave):
        cfg = BOSS_CONFIGS.get(wave, BOSS_CONFIGS[50])
        self.etype = 'boss'; self.wave = wave
        self.x = WIDTH // 2; self.y = -60; self.target_y = 100
        self.hp = cfg['hp']; self.max_hp = cfg['hp']
        self.speed = cfg['speed']; self.color = cfg['color']
        self.size = cfg['size']; self.w = cfg['size']; self.h = cfg['size']
        self.phases = cfg['phases']; self.phase = 0; self.alive = True
        self.move_timer = 0; self.shoot_timer = 60; self.shoot_cd = 60; self.random_bullet_timer = 0
        self.name = cfg['name']; self.invincible = 0
        self.freeze_timer = 0; self.freeze_level = 0; self._phase1_summon = False; self.slow_mult = 1.0; self.slow_timer = 0
        self.reached_target = False
        self.frozen = 0
        self.target_x = WIDTH // 2
        self.bullet_dmg = 1; self.contact_dmg = 2
        self.zigzag_dir = 1; self.zigzag_timer = 0
        self.teleport_timer = 0; self.heal_timer = 0
        self.shield_active = False
        self.ghost_phase = False; self.ghost_timer = 0
        self.grav_radius = 0; self.stun_timer = 0
        self.turret_angle = 0
        self.poison_timer = 0; self.poison_dps = 0; self.poison_tick = 0
    def update(self, enemies=None, player=None):
        # Magnet freeze - move to target and stay
        if self.frozen > 0:
            self.frozen -= 1
            # Move towards target position
            dx = self.target_x - self.x
            dy = self.target_y - self.y
            dist = math.hypot(dx, dy)
            if dist > 5:
                self.x += dx / dist * 3
                self.y += dy / dist * 3
            return
        if self.invincible > 0: self.invincible -= 1
        if getattr(self, 'stun_timer', 0) > 0:
            self.stun_timer -= 1
            return
        # 暗影冲刺更新
        if getattr(self, 'dash_timer', 0) > 0:
            self.dash_timer -= 1
            if self.dash_timer <= 0:
                # 冲刺结束，恢复移速
                self.speed = getattr(self, 'dash_orig_speed', self.speed)
                self.dash_timer = 0
        if self.freeze_timer > 0: self.freeze_timer -= 1; return
        if self.slow_timer > 0:
            self.slow_timer -= 1
            if self.slow_timer <= 0: self.slow_mult = 1.0
        if not self.reached_target:
            if self.y < self.target_y: self.y += 2 * self.slow_mult; return
            self.reached_target = True
        self.move_timer += 1
        if self.phase == 1 and self.random_bullet_timer > 0: self.random_bullet_timer -= 1
        if self.phase == 0 and self.hp <= self.max_hp // 3:
            self.phase = 1; self.invincible = 60; self._phase1_summon = True; self.shoot_cd = 60
        self.x += math.sin(self.move_timer * 0.02) * (self.speed + self.phase * 0.5) * self.slow_mult
        self.y = self.target_y + math.sin(self.move_timer * 0.015) * 30 * self.slow_mult
        self.x = max(self.size, min(WIDTH - self.size, self.x))
        if self.shoot_timer > 0: self.shoot_timer -= 1
    def shoot(self, player=None):
        bullets = []
        if not self.alive: return bullets
        if self.shoot_timer > 0 or not self.reached_target: return bullets
        self.shoot_timer = self.shoot_cd; spd = 0.88; w = self.wave
        if self.phase == 0:
            if w == 5:
                for off in [-30, 0, 30]: bullets.append(Bullet(self.x+off, self.y+self.h//2, 0, spd, self.color, 9, 1, False))
            elif w == 10:
                for a in [-0.4, -0.2, 0, 0.2, 0.4]: bullets.append(Bullet(self.x, self.y+self.h//2, math.sin(a)*spd, math.cos(a)*spd, self.color, 9, 1, False))
            elif w == 15:
                for a in [-0.5, -0.25, 0, 0.25, 0.5]: bullets.append(Bullet(self.x, self.y+self.h//2, math.sin(a)*spd, math.cos(a)*spd, self.color, 9, 1, False))
            elif w == 20:
                for off in [-25, 0, 25]: bullets.append(Bullet(self.x+off, self.y+self.h//2, 0, spd, self.color, 9, 1, False))
                for off in [-15, 15]: bullets.append(Bullet(self.x+off, self.y+self.h//2, 0, spd*0.8, self.color, 9, 1, False))
            elif w == 25:
                for i in range(6): a=i*math.pi/3; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
            elif w == 30:
                for i in range(8): a=i*math.pi/4; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
            elif w == 35:
                for a in [-0.5, -0.3, -0.1, 0.1, 0.3, 0.5]: bullets.append(Bullet(self.x, self.y+self.h//2, math.sin(a)*spd*1.2, math.cos(a)*spd, self.color, 9, 1, False))
            elif w == 40:
                for i in range(10): a=i*math.pi/5; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*1.1, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
            elif w == 45:
                for i in range(8): a=i*math.pi/4; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*1.1, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0: bullets.append(Bullet(self.x, self.y+self.h//2, dx/d*spd*1.3, dy/d*spd*1.3, self.color, 9, 2, False))
            else:  # wave 50
                for i in range(12): a=i*math.pi/6; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*1.1, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0:
                        for off in [-20, 0, 20]: bullets.append(Bullet(self.x+off, self.y+self.h//2, dx/d*spd*1.2, dy/d*spd*1.2, self.color, 9, 2, False))
        else:  # Phase 1
            if w == 5:
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0: lb=Bullet(self.x, self.y+self.h//2, dx/d*spd*1.2, dy/d*spd*1.2, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=120
                    for a in [random.uniform(-1,-0.3), random.uniform(0.3,1)]: bullets.append(Bullet(self.x, self.y+self.h//2, a*spd, spd, self.color, 9, 1, False))
            elif w == 10:
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0:
                        for ang in [-0.3, 0, 0.3]: bullets.append(Bullet(self.x, self.y+self.h//2, (dx/d+math.sin(ang))*spd, (dy/d+math.cos(ang))*spd, self.color, 9, 1, False))
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=120
                    for a in [random.uniform(-1,-0.3), random.uniform(0.3,1)]: bullets.append(Bullet(self.x, self.y+self.h//2, a*spd, spd, self.color, 9, 1, False))
            elif w == 15:
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0:
                        for off in [-15, 15]: lb=Bullet(self.x+off, self.y+self.h//2, dx/d*spd*1.1, dy/d*spd*1.1, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=180
                    for i in range(8): a=i*math.pi/4; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd, self.color, 9, 1, False))
            elif w == 20:
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0:
                        for off in [-20, 0, 20]: bullets.append(Bullet(self.x+off, self.y+self.h//2, dx/d*spd*1.2, dy/d*spd*1.2, self.color, 9, 1, False))
                sa=self.move_timer*0.15
                for i in range(4): a=sa+i*math.pi/2; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*0.8, math.sin(a)*spd*0.8+spd*0.5, self.color, 9, 1, False))
            elif w == 25:
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0:
                        for i in range(3): lb=Bullet(self.x, self.y+self.h//2, dx/d*spd*1.1, dy/d*spd*1.1, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=120
                    for a in [random.uniform(-1.2,-0.3), random.uniform(-0.1,0.1), random.uniform(0.3,1.2)]: bullets.append(Bullet(self.x, self.y+self.h//2, a*spd, spd, self.color, 9, 1, False))
            elif w == 30:
                sa=self.move_timer*0.12
                for i in range(6): a=sa+i*math.pi/3; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd*0.6+spd*0.4, self.color, 9, 1, False))
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0: lb=Bullet(self.x, self.y+self.h//2, dx/d*spd*1.2, dy/d*spd*1.2, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=150
                    for a in [random.uniform(-1,-0.2), random.uniform(0.2,1)]: bullets.append(Bullet(self.x, self.y+self.h//2, a*spd, spd, self.color, 9, 1, False))
            elif w == 35:
                for i in range(3): lb=Bullet(self.x, self.y+self.h//2, 0, -spd*1.2, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=100
                    for a in [random.uniform(-1.2,-0.3), random.uniform(-0.2,0.2), random.uniform(0.3,1.2)]: bullets.append(Bullet(self.x, self.y+self.h//2, a*spd*1.1, spd, self.color, 9, 1, False))
                sa=self.move_timer*0.1
                for i in range(4): a=sa+i*math.pi/2; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*0.7, math.sin(a)*spd*0.7+spd*0.4, self.color, 9, 1, False))
            elif w == 40:
                sa=self.move_timer*0.1
                for i in range(8): a=sa+i*math.pi/4; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
                sa2=-self.move_timer*0.08
                for i in range(6): a=sa2+i*math.pi/3; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*0.7, math.sin(a)*spd*0.7+spd*0.3, self.color, 9, 1, False))
                if player:
                    dx=player.x-self.x; dy=player.y-self.y; d=math.hypot(dx,dy)
                    if d>0: lb=Bullet(self.x, self.y+self.h//2, dx/d*spd*1.2, dy/d*spd*1.2, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
            elif w == 45:
                for i in range(4): lb=Bullet(self.x, self.y+self.h//2, 0, -spd*1.2, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                sa=self.move_timer*0.1
                for i in range(6): a=sa+i*math.pi/3; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*0.9, math.sin(a)*spd*0.9+spd*0.4, self.color, 9, 1, False))
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=120
                    for i in range(4): a=random.uniform(0,math.pi*2); bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd, self.color, 9, 1, False))
            else:  # wave 50
                for i in range(5): lb=Bullet(self.x, self.y+self.h//2, 0, -spd*1.2, self.color, 9, 1, False); lb.homing=1; bullets.append(lb)
                sa=self.move_timer*0.12
                for i in range(10): a=sa+i*math.pi/5; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd, math.sin(a)*spd*0.5+spd*0.5, self.color, 9, 1, False))
                sa2=-self.move_timer*0.09
                for i in range(8): a=sa2+i*math.pi/4; bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*0.8, math.sin(a)*spd*0.8+spd*0.3, self.color, 9, 2, False))
                if self.random_bullet_timer<=0:
                    self.random_bullet_timer=100
                    for i in range(6): a=random.uniform(0,math.pi*2); bullets.append(Bullet(self.x, self.y+self.h//2, math.cos(a)*spd*1.1, math.sin(a)*spd*1.1, self.color, 9, 1, False))
        for b in bullets: b.friendly = False
        return bullets
    def should_summon(self): return 1 if self.phase == 0 else 3
    def take_damage(self, dmg=1):
        if self.invincible > 0: return False
        self.hp -= dmg
        if self.hp <= 0: self.alive = False; return True
        return False
    def draw(self, surface):
        if not self.alive: return
        if self.invincible > 0 and (self.invincible // 3) % 2 == 0: return
        draw_pixel_art(surface, BOSS_ART, int(self.x), int(self.y), self.size // 8, {1: self.color, 2: WHITE, 3: NEON_YELLOW})
        if self.phase > 0:
            # 预创建Surface避免每帧创建
            if not hasattr(self, '_phase_surf'):
                self._phase_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
                pygame.draw.circle(self._phase_surf, (*NEON_RED, 60), (self.size, self.size), self.size, 3)
            surface.blit(self._phase_surf, (int(self.x - self.size), int(self.y - self.size)))
        bw = 80; bx = int(self.x - bw // 2); by = int(self.y - self.size - 10)
        pygame.draw.rect(surface, DARK_GRAY, (bx, by, bw, 6))
        ratio = max(0, self.hp / self.max_hp)
        bar_color = NEON_GREEN if ratio > 0.5 else NEON_YELLOW if ratio > 0.25 else NEON_RED
        pygame.draw.rect(surface, bar_color, (bx, by, int(bw * ratio), 6))
        # 使用FloatingText的字体缓存，Boss名字用18号字体
        font = FloatingText._get_font(18)
        name_surf = font.render(self.name, True, self.color)
        surface.blit(name_surf, (int(self.x - name_surf.get_width() // 2), by - 18))
# ============================================================
# Part 7: Base Class
# ============================================================
class Base:
    def __init__(self, bonus=0):
        self.x = WIDTH // 2; self.y = HEIGHT - 30; self.w = WIDTH; self.h = 30
        self.max_hp = 20 + bonus; self.hp = self.max_hp; self.alive = True
        self.regen_timer = 0; self.regen_speed = 1; self.regen_amount = 1; self.invincible = 0; self.shield = 0; self.temp_hp = 0
    def update(self):
        if not self.alive: return
        self.regen_timer += 1
        if self.invincible > 0: self.invincible -= 1
        # 暗影冲刺更新
        if getattr(self, 'dash_timer', 0) > 0:
            self.dash_timer -= 1
            if self.dash_timer <= 0:
                # 冲刺结束，恢复移速
                self.speed = getattr(self, 'dash_orig_speed', self.speed)
                self.dash_timer = 0
        interval = max(60, 300 - (self.regen_speed - 1) * 30)
        if self.regen_timer >= interval:
            self.regen_timer = 0
            if self.hp < self.max_hp:
                self.hp = min(self.max_hp, self.hp + self.regen_amount)
    def take_damage(self, dmg=1):
        if self.invincible > 0: return False
        if self.shield > 0: self.shield -= 1; return False
        self.hp -= dmg
        if self.hp <= 0: self.alive = False; return True
        return False
    def draw(self, surface):
        if not self.alive: return
        c1 = (255, 215, 0) if self.invincible > 0 and (self.invincible // 4) % 2 == 0 else NEON_BLUE
        c2 = (255, 255, 100) if self.invincible > 0 and (self.invincible // 4) % 2 == 0 else NEON_CYAN
        pygame.draw.rect(surface, c1, (0, int(self.y - self.h // 2), self.w, self.h))
        pygame.draw.rect(surface, c2, (2, int(self.y - self.h // 2 + 2), self.w - 4, self.h - 4))
        if self.shield > 0: pygame.draw.rect(surface, (255,255,100), (0, int(self.y - self.h//2 - 4), self.w, 4))
        # HP bar
        bw = 200; bx = WIDTH // 2 - bw // 2; by = int(self.y - self.h // 2 - 12)
        pygame.draw.rect(surface, DARK_GRAY, (bx, by, bw, 6))
        ratio = max(0, self.hp / self.max_hp)
        bar_color = NEON_GREEN if ratio > 0.5 else NEON_YELLOW if ratio > 0.25 else NEON_RED
        pygame.draw.rect(surface, bar_color, (bx, by, int(bw * ratio), 6))
        if self.temp_hp > 0:
            temp_ratio = min(1.0, self.temp_hp / max(1, self.max_hp))
            pygame.draw.rect(surface, NEON_BLUE, (bx + int(bw * ratio), by, int(bw * temp_ratio), 6))
        # HP text
        try:
            font = FloatingText._get_font(14)
            txt = font.render(f'基地 {self.hp}/{self.max_hp}' + (f' +{self.temp_hp}' if self.temp_hp > 0 else ''), True, WHITE)
            surface.blit(txt, (WIDTH // 2 - txt.get_width() // 2, by - 18))
        except: pass
    def rect(self):
        return pygame.Rect(0, int(self.y - self.h // 2), self.w, self.h)
# ============================================================
# Part 8: Upgrade Pool
# ============================================================
UPGRADE_POOL = {
    'move_speed': {'name': '移动速度', 'desc': '每级移速+0.5 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 15},
    'atk_speed': {'name': '攻击速度', 'desc': '每级射速-15%，最少0.1秒', 'max': 999, 'category': 'basic', 'cost': 25},
    'atk': {'name': '攻击力', 'desc': '每级攻击力+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'revive': {'name': '快速复活', 'desc': '每级复活时间-35% (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 50},
    'player_hp': {'name': '玩家血量', 'desc': '每级最大HP+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 15},
    'big_shot': {'name': '子弹增大', 'desc': '每级+现有大小//2 (加速增大, 无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'base_hp': {'name': '基地血量', 'desc': '每级基地HP+5 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 12},
    'regen_speed': {'name': '玩家回血速', 'desc': '每级回血间隔缩短 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 25},
    'regen_amount': {'name': '玩家回血量', 'desc': '每级回血量+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 25},
    'base_regen_speed': {'name': '基地回血速', 'desc': '每级基地回血间隔缩短 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'base_regen_amount': {'name': '基地回血量', 'desc': '每级基地回血量+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'pierce': {'name': '穿透', 'desc': 'Lv1:穿透1 Lv2:穿透分裂 Lv3:穿透10次', 'max': 3, 'category': 'passive', 'cost': 30},
    'homing': {'name': '追踪', 'desc': 'Lv1: 子弹轻度追踪  Lv2: 追踪强度翻倍', 'max': 3, 'category': 'passive', 'cost': 35},
    'shield_shot': {'name': '弹幕护卫', 'desc': 'Lv1: -20/+20度各2发  Lv2: -20/0/+20度各1发(无主弹)', 'max': 3, 'category': 'passive', 'cost': 40},
    'big_bomb': {'name': '爆炸弹', 'desc': 'Lv1: 8%概率发射爆炸弹  Lv2: 概率升至16%', 'max': 3, 'category': 'passive', 'cost': 45},
    'vampire': {'name': '吸血', 'desc': 'Lv1: 击杀敌人回复3%HP  Lv2: 回复6%HP', 'max': 3, 'category': 'passive', 'cost': 40},
    'freeze': {'name': '冰冻', 'desc': 'Lv1: 子弹减速敌人20%  Lv2: 减速40%', 'max': 3, 'category': 'passive', 'cost': 35},
    'knockback': {'name': '击退', 'desc': 'Lv1:20px Lv2:50px Lv3:80px 击退敌人', 'max': 3, 'category': 'passive', 'cost': 40},
    'stun': {'name': '眩晕', 'desc': 'Lv1:0.5s Lv2:1.5s Lv3:3s 命中敌人眩晕', 'max': 3, 'category': 'passive', 'cost': 45},
'bounce': {'name': '弹弹乐', 'desc': 'Lv1: 弹射4颗 | Lv2: 弹射8颗 | Lv3: 弹射12颗', 'max': 3, 'category': 'passive', 'cost': 35},
'a_shield': {'name': '护盾', 'desc': 'Lv1:5s CD40s | Lv2:10s CD35s | Lv3:15s CD30s', 'max': 3, 'category': 'active', 'cost': 60},
    'a_bomb': {'name': '全屏炸弹', 'desc': 'Lv1: 清屏并造成大伤害 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 80},
    'a_slow': {'name': '时间减速', 'desc': 'Lv1: 全体敌人减速5秒 (CD 25s)', 'max': 3, 'category': 'active', 'cost': 50},
    'a_beam': {'name': '粒子光束', 'desc': 'Lv1: 发射正面大范围光束 (CD 15s)', 'max': 3, 'category': 'active', 'cost': 55},
'a_barrage': {'name': '弹幕风暴', 'desc': 'Lv1:30发 CD20s | Lv2:30发 CD15s | Lv3:30发 CD10s', 'max': 3, 'category': 'active', 'cost': 65},
'a_dash': {'name': '暗影冲刺', 'desc': 'Lv1:2s CD20s | Lv2:3s CD18s | Lv3:4s CD16s 移速x5 击退50px', 'max': 3, 'category': 'active', 'cost': 40},
    'a_magnet': {'name': '磁铁', 'desc': 'Lv1: 将敌人吸到屏幕中央并冻结5秒 (CD 15s)', 'max': 3, 'category': 'active', 'cost': 45},
    'a_drone': {'name': '僚机', 'desc': 'Lv1: 召唤跟随射击僚机8秒 (CD 20s)', 'max': 3, 'category': 'active', 'cost': 60},
    'a_heal': {'name': '治疗', 'desc': 'Lv1: 立即回复3HP (CD 12s)', 'max': 3, 'category': 'active', 'cost': 35},
    'a_freeze_zone': {'name': '冰冻领域', 'desc': 'Lv1:冻3s Lv2:冻5s Lv3:冻8s (CD 25s)', 'max': 3, 'category': 'active', 'cost': 70},
    'a_meteor': {'name': '陨石雨', 'desc': 'Lv1:20枚 Lv2:30枚 Lv3:40枚 各方向反弹 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 80},
'a_tornado': {'name': '龙卷风', 'desc': 'Lv1:每20px发射1颗(CD20s) Lv2:每15px(CD20s) Lv3:每15px(CD15s) 无限穿透+击退', 'max': 3, 'category': 'active', 'cost': 65},
'a_holy_baptism': {'name': '圣光洗礼', 'desc': 'Lv1:全屏1伤击退x3 | Lv2:x6 | Lv3:x9 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 85},
    'a_shadow_drain': {'name': '暗影吸血', 'desc': 'Lv1:伤害x3 Lv2:x5 Lv3:x8 吸血全体 (CD 15s)', 'max': 3, 'category': 'active', 'cost': 55},
    'a_mech_storm': {'name': '机甲风暴', 'desc': 'Lv1:4架僚机 Lv2:6架 Lv3:8架 每架每秒发射1枚瞄准最近敌人子弹 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 75},
    'a_shadow_clone': {'name': '隐身分身术', 'desc': 'Lv1:2架 Lv2:4架 Lv3:6架 同步跟随战机 (CD 25s)', 'max': 3, 'category': 'active', 'cost': 75},
    'damage_reduce': {'name': '科技护甲', 'desc': 'Lv1:减伤10% Lv2:20% Lv3:30% (第二章解锁)', 'max': 3, 'category': 'basic', 'cost': 45},
    'resist_expand': {'name': '护盾涂层', 'desc': '额外减伤+5% (无限叠加，第二章解锁)', 'max': 999, 'category': 'basic', 'cost': 35},
    'a_railgun': {'name': '电磁轨道炮', 'desc': 'Lv1:贯穿伤害 Lv2:更高伤害 Lv3:附带眩晕 (CD 20s，第二章解锁)', 'max': 3, 'category': 'active', 'cost': 80},
    'a_plasma_turret': {'name': '等离子炮台', 'desc': 'Lv1:1座 Lv2:2座 Lv3:3座 自动射击 (CD 25s，第二章解锁)', 'max': 3, 'category': 'active', 'cost': 85},
    'a_toxic_spit': {'name': '毒液喷射', 'desc': 'Lv1:持续中毒 Lv2:更高伤害 Lv3:范围毒雾 (CD 12s，第三章解锁)', 'max': 3, 'category': 'active', 'cost': 70},
    'a_bio_missile': {'name': '生化导弹', 'desc': 'Lv1:2枚 Lv2:3枚 Lv3:4枚 自动追踪爆炸 (CD 18s，第三章解锁)', 'max': 3, 'category': 'active', 'cost': 90},
    'a_quantum_shield': {'name': '量子护盾', 'desc': 'Lv1:3s Lv2:5s Lv3:8s 无敌+反弹 (CD 25s)', 'max': 3, 'category': 'active', 'cost': 80},
    'a_emp_pulse': {'name': 'EMP脉冲', 'desc': 'Lv1:眩晕2s Lv2:3s Lv3:5s 全屏敌机 (CD 20s)', 'max': 3, 'category': 'active', 'cost': 75},
    'a_tactical_drones': {'name': '战术无人机群', 'desc': 'Lv1:3架 Lv2:5架 Lv3:8架 环绕射击 (CD 25s)', 'max': 3, 'category': 'active', 'cost': 85},
    'a_energy_overload': {'name': '能量过载', 'desc': 'Lv1:5s Lv2:8s Lv3:12s 攻速x3 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 90},
    'a_time_fold': {'name': '时空折叠', 'desc': 'Lv1:3s Lv2:5s Lv3:8s 敌方子弹减速 (CD 20s)', 'max': 3, 'category': 'active', 'cost': 70},
    'a_magnetic_storm': {'name': '磁暴牵引', 'desc': 'Lv1:80px Lv2:120px Lv3:160px 吸引敌机 (CD 18s)', 'max': 3, 'category': 'active', 'cost': 65},
    'a_antimatter_bomb': {'name': '反物质弹', 'desc': 'Lv1:全屏30伤 Lv2:50伤 Lv3:80伤 (CD 35s)', 'max': 3, 'category': 'active', 'cost': 100},
    'a_holo_decoy': {'name': '全息诱饵', 'desc': 'Lv1:1个 Lv2:2个 Lv3:3个 吸引敌弹 (CD 20s)', 'max': 3, 'category': 'active', 'cost': 60},
    'a_spine_burst': {'name': '脊刺爆发', 'desc': 'Lv1:20伤 Lv2:35伤 Lv3:50伤 周围AOE (CD 15s)', 'max': 3, 'category': 'active', 'cost': 70},
    'a_parasite_spore': {'name': '寄生孢子', 'desc': 'Lv1:命中扩散 Lv2:范围更大 Lv3:持续感染 (CD 12s)', 'max': 3, 'category': 'active', 'cost': 65},
    'a_devour_evo': {'name': '吞噬进化', 'desc': 'Lv1:击杀+1atk Lv2:+2atk Lv3:+3atk (永久)', 'max': 3, 'category': 'active', 'cost': 55},
    'a_corrode_zone': {'name': '腐蚀领域', 'desc': 'Lv1:区域持续掉血 Lv2:范围更大 Lv3:伤害更高 (CD 18s)', 'max': 3, 'category': 'active', 'cost': 75},
    'a_toxic_bomb': {'name': '毒爆弹', 'desc': 'Lv1:爆炸中毒 Lv2:范围更大 Lv3:伤害翻倍 (CD 15s)', 'max': 3, 'category': 'active', 'cost': 70},
    'a_bio_armor': {'name': '生物护甲', 'desc': 'Lv1:减伤20% Lv2:35% Lv3:50% 持续10s (CD 25s)', 'max': 3, 'category': 'active', 'cost': 80},
    'a_hive_spawn': {'name': '母巢孵化', 'desc': 'Lv1:2只 Lv2:4只 Lv3:6只 生物小兵 (CD 20s)', 'max': 3, 'category': 'active', 'cost': 85},
    'a_alien_split': {'name': '异形分裂体', 'desc': 'Lv1:1个 Lv2:2个 Lv3:3个 分裂攻击 (CD 22s)', 'max': 3, 'category': 'active', 'cost': 80},
    'u_orbital_laser': {'name': '天基激光', 'desc': '全屏定点横扫高伤 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_orbital_bomb': {'name': '轨道轰炸', 'desc': '随机轰炸全场敌人 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_cyber_storm': {'name': '赛博风暴', 'desc': '全屏电磁风暴持续5s (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_quantum_annihil': {'name': '量子殦灭', 'desc': '中心大范围殦灭爆破 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_overclock_barrage': {'name': '超频弹幕', 'desc': '10s射速x5 弹幕x3 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_plasma_array': {'name': '等离子阵列', 'desc': '部署6座自动炮台10s (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_time_freeze': {'name': '时空冻结', 'desc': '全场敌机冻结5s (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_emp_annihil': {'name': '全域EMP', 'desc': '全屏眩晕+清弹+伤害 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_shield_matrix': {'name': '护盾矩阵', 'desc': '无敌10s+回满HP (CD 90s)', 'max': 1, 'category': 'ultimate', 'cost': 150},
    'u_fusion_strike': {'name': '核聚变打击', 'desc': '超大范围毁灭伤害 (CD 90s)', 'max': 1, 'category': 'ultimate', 'cost': 150},
    'u_hive_summon': {'name': '异形母巢', 'desc': '召唤生物小兵10s (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_abyss_devour': {'name': '深渊吞噬', 'desc': '全屏吸血攻击回复HP (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_bloodvine_frenzy': {'name': '血藤狂潮', 'desc': '全场藤蔓缠绕敌机 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_spore_storm': {'name': '孢子风暴', 'desc': '全屏中毒感染8s (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_corrode_rain': {'name': '腐蚀之雨', 'desc': '全屏腐蚀雨10s (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_gene_surge': {'name': '基因暴走', 'desc': '10s攻击x3 速度x2 吸血50% (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_swarm_tide': {'name': '虫潮涌动', 'desc': '大量虫群自动追踪攻击 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_toxin_nova': {'name': '毒核爆裂', 'desc': '超大范围毒爆持续中毒 (CD 60s)', 'max': 1, 'category': 'ultimate', 'cost': 120},
    'u_evo_fury': {'name': '进化狂怒', 'desc': '10s全属性x2 (CD 90s)', 'max': 1, 'category': 'ultimate', 'cost': 150},
    'u_doomsday_bio': {'name': '终焉生物兵器', 'desc': '召唤终极生物兵器 (CD 90s)', 'max': 1, 'category': 'ultimate', 'cost': 150},
'mutation_1': {'name': '质变I', 'desc': '每个战机获得独有属性加成 (15%几率出现)', 'max': 1, 'category': 'mutation', 'cost': 80},
    'mutation_2': {'name': '质变II', 'desc': '射速x3 伤害x3 全角色固定 (3%几率出现)', 'max': 1, 'category': 'mutation', 'cost': 120},
    'mutation_3': {'name': '质变III', 'desc': '解锁超级特效 每个战机不同 (1%几率出现)', 'max': 1, 'category': 'mutation', 'cost': 150},
    'c1_armor_break': {'name': '\u7834\u7532\u51b2\u51fb', 'desc': 'Lv1:20%|Lv2:35%|Lv3:50% (\u7b2c\u4e00\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 40},
    'c1_chain': {'name': '\u94fe\u5f0f\u95ea\u7535', 'desc': 'Lv1:1\u8df3|Lv2:2\u8df3|Lv3:3\u8df3 (\u7b2c\u4e00\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 50},
    'c1_mark': {'name': '\u730e\u6740\u6807\u8bb0', 'desc': 'Lv1:30%|Lv2:50%|Lv3:80% (\u7b2c\u4e00\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 45},
    'u_chain_storm': {'name': '\u94fe\u5f0f\u96f7\u66b4', 'desc': '\u5168\u5c4f\u94fe\u5f0f\u95ea\u7535 (CD 60s, \u7b2c\u4e00\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'c2_gravity_field': {'name': '\u91cd\u529b\u573a', 'desc': 'Lv1:100px|Lv2:140px|Lv3:180px (\u7b2c\u4e8c\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 55},
    'c2_disintegrate': {'name': '\u89e3\u4f53\u5c04\u7ebf', 'desc': 'Lv1:2%|Lv2:3%|Lv3:5% (\u7b2c\u4e8c\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 60},
    'u_rift_overload': {'name': '\u88c2\u9699\u8fc7\u8f7d', 'desc': '\u5168\u5c4f\u6807\u8bb0+\u7834\u7532+\u7729\u6655 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_quantum_echo': {'name': '\u91cf\u5b50\u56de\u58f0', 'desc': '\u53ec\u5524\u5206\u8eab+\u65e0\u654c 3s (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_phase_cannon': {'name': '\u76f8\u4f4d\u70ae', 'desc': '\u5168\u5c4f\u4f24\u5bb3+\u89e3\u4f53 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_gravity_crush': {'name': '\u5f15\u529b\u78be\u538b', 'desc': '\u4e2d\u5fc3\u5f15\u529b\u78be\u538b+\u5927\u8303\u56f4\u4f24\u5bb3 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_plasma_wave': {'name': '\u7b49\u79bb\u5b50\u6ce2', 'desc': '\u524d\u65b9\u7b49\u79bb\u5b50\u6d6a\u6f6e\u626b\u5c04 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_quantum_split': {'name': '\u91cf\u5b50\u5206\u88c2', 'desc': '\u6240\u6709\u5b50\u5f39\u5206\u88c2\u4e3a3\u679a (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_time_accel': {'name': '\u65f6\u95f4\u52a0\u901f', 'desc': '10s\u5c04\u901fx3 \u79fb\u901fx2 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_emp_field': {'name': '\u7535\u78c1\u9886\u57df', 'desc': '\u5168\u5c4f\u7729\u66553s+\u6e05\u5f39 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_drone_swarm': {'name': '\u65e0\u4eba\u673a\u7fa4', 'desc': '\u53ec\u55246\u5ea7\u81ea\u52a8\u70ae\u53f010s (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_laser_grid': {'name': '\u6fc0\u5149\u7f51\u683c', 'desc': '\u5168\u5c4f\u4ea4\u53c9\u6fc0\u5149\u7f51 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_shock_pulse': {'name': '\u51b2\u51fb\u8109\u51b2', 'desc': '\u73a9\u5bb6\u4e3a\u4e2d\u5fc3\u7206\u51fa\u51b2\u51fb\u6ce2 (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_phase_shift': {'name': '\u76f8\u4f4d\u504f\u79fb', 'desc': '10s\u95ea\u907f\u738780% (CD 60s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_fusion_core': {'name': '\u805a\u53d8\u6838\u5fc3', 'desc': '\u8d85\u5927\u8303\u56f4\u805a\u53d8\u7206\u70b8 (CD 90s, \u7b2c\u4e8c\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 150},
    'c3_link': {'name': '\u751f\u547d\u94fe\u63a5', 'desc': 'Lv1:50%|Lv2:70%|Lv3:100% (\u7b2c\u4e09\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 55},
    'u_plague_nexus': {'name': '\u7634\u75ab\u67a2\u7ebd', 'desc': '\u5168\u5c4f\u4e2d\u6bd2+\u6807\u8bb0 (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_hive_mind': {'name': '\u8702\u5de2\u610f\u8bc6', 'desc': '\u8f6c\u53165\u4e2a\u654c\u4eba\u4e3a\u53cb\u519b (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_time_rot': {'name': '\u65f6\u8870\u8150\u8680', 'desc': '\u5168\u5c4f\u89e3\u4f53+\u51bb\u7ed3 2s (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_acid_rain': {'name': '\u9178\u96e8', 'desc': '\u5168\u5c4f\u9178\u96e8\u6301\u7eed8s (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_spore_burst': {'name': '\u5b62\u5b50\u7206\u53d1', 'desc': '\u73a9\u5bb6\u5468\u56f4\u5b62\u5b50\u7206\u53d1 (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_tentacle_grasp': {'name': '\u89e6\u624b\u6293\u53d6', 'desc': '\u89e6\u624b\u6293\u53d6\u654c\u4eba+\u4f24\u5bb3 (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_bio_shield': {'name': '\u751f\u7269\u62a4\u76fe', 'desc': '8s\u751f\u7269\u62a4\u76fe+\u56de\u8840 (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_venom_cloud': {'name': '\u6bd2\u96fe', 'desc': '\u5168\u5c4f\u6bd2\u96fe\u6301\u7eed6s (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_parasite_bomb': {'name': '\u5bc4\u751f\u70b8\u5f39', 'desc': '\u5bc4\u751f\u70b8\u5f39\u611f\u67d3\u5468\u56f4\u654c\u4eba (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_mutagen_wave': {'name': '\u8bf1\u53d8\u6ce2', 'desc': '\u5168\u5c4f\u654c\u4eba\u5c5e\u6027\u524a\u5f3150% (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_root_trap': {'name': '\u6839\u987b\u9677\u9631', 'desc': '\u6839\u987b\u7f20\u7ed5\u654c\u4eba4s+\u4f24\u5bb3 (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_flesh_golem': {'name': '\u8840\u8089\u5080\u5121', 'desc': '\u53ec\u5524\u8840\u8089\u5080\u5121\u4f5c\u621810s (CD 60s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},
    'u_organism_nova': {'name': '\u751f\u4f53\u65b0\u661f', 'desc': '\u8d85\u5927\u8303\u56f4\u751f\u7269\u7206\u70b8 (CD 90s, \u7b2c\u4e09\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 150},

}
# ============================================================
# Part 9: Game Class
# ============================================================
# ============================================================
# Part 9: Game Class  
# ============================================================
# Wave enemy composition: wave -> [(type, count), ...]
WAVE_ENEMIES = {
    1: [('grunt', 8)],
    2: [('grunt', 6), ('basic', 2)],
    3: [('grunt', 5), ('basic', 3), ('shooter', 1)],
    4: [('grunt', 4), ('basic', 3), ('shooter', 2)],
    5: [('basic', 5)],  # boss wave, minions only
    6: [('basic', 4), ('fast', 3)],
    7: [('basic', 4), ('shooter', 2), ('tank', 2)],
    8: [('basic', 3), ('fast', 3), ('tank', 2)],
    9: [('basic', 4), ('shooter', 3), ('fast', 2)],
    10: [('basic', 5)],
    11: [('basic', 4), ('spread', 3), ('shooter', 2)],
    12: [('basic', 3), ('zigzag', 4), ('fast', 2)],
    13: [('basic', 4), ('rusher', 3), ('shooter', 2)],
    14: [('basic', 3), ('splitter', 3), ('tank', 2)],
    15: [('basic', 5)],
    16: [('sniper', 3), ('bomber', 3), ('basic', 3)],
    17: [('basic', 4), ('bomber', 3), ('spiral', 2)],
    18: [('basic', 3), ('teleport', 3), ('fast', 3)],
    19: [('basic', 4), ('shield', 2), ('healer', 2)],
    20: [('basic', 5)],
    21: [('mirror', 3), ('parasite', 3), ('basic', 3)],
    22: [('basic', 4), ('swarm', 3), ('fast', 3)],
    23: [('basic', 3), ('turret', 3), ('tank', 2)],
    24: [('basic', 4), ('ghost', 3), ('sniper', 2)],
    25: [('basic', 5)],
    26: [('gravity', 3), ('bomber', 3), ('basic_adv', 3)],
    27: [('basic_adv', 4), ('spread_adv', 3), ('spiral', 3)],
    28: [('basic_adv', 3), ('turret_adv', 3), ('teleport', 3)],
    29: [('basic_adv', 4), ('ghost_adv', 3), ('gravity', 2)],
    30: [('basic_adv', 5)],
    31: [('basic_adv', 4), ('fast_adv', 3), ('tank_adv', 2)],
    32: [('basic_adv', 3), ('shooter_adv', 3), ('spread_adv', 3)],
    33: [('basic_adv', 4), ('zigzag_adv', 3), ('sniper_adv', 2)],
    34: [('basic_adv', 3), ('rusher_adv', 3), ('splitter_adv', 3)],
    35: [('basic_adv', 5)],
    36: [('basic_adv', 4), ('bomber_adv', 3), ('spiral_adv', 3)],
    37: [('basic_adv', 3), ('teleport_adv', 3), ('shield_adv', 3)],
    38: [('basic_adv', 4), ('healer_adv', 2), ('mirror_adv', 3)],
    39: [('basic_adv', 3), ('parasite_adv', 3), ('swarm_adv', 3)],
    40: [('basic_adv', 5)],
    41: [('basic_adv', 4), ('turret_adv', 3), ('ghost_adv', 3)],
    42: [('basic_adv', 3), ('gravity_adv', 3), ('bomber_adv', 3)],
    43: [('basic_adv', 4), ('fast_adv', 3), ('tank_adv', 3)],
    44: [('basic_adv', 3), ('shooter_adv', 3), ('spread_adv', 3)],
    45: [('basic_adv', 5)],
    46: [('basic_adv', 4), ('sniper_adv', 3), ('spiral_adv', 3)],
    47: [('basic_adv', 3), ('teleport_adv', 3), ('shield_adv', 3)],
    48: [('basic_adv', 4), ('healer_adv', 2), ('mirror_adv', 3)],
    49: [('basic_adv', 3), ('parasite_adv', 3), ('swarm_adv', 3)],
    50: [('basic_adv', 8)],
    70: [('carrier', 2), ('hacker', 3), ('tank_adv', 4)],
    100: [('leech', 4), ('spitter', 4), ('tank_adv', 4)],
    120: [('carrier', 3), ('leech', 4), ('spitter', 4), ('tank_adv', 4)],
    150: [('carrier', 4), ('hacker', 4), ('leech', 4), ('spitter', 4)],
}

def _calc_bullet_size(big_shot):
    s = 9.0
    for _ in range(big_shot):
        s += -(-int(s) // 3)
    return int(s)

class Game:
    SM='menu';SFS='select';SPA='playing';SPS='pause';SUP='upgrade';SGO='gameover';SVI='victory'
    MAX_BULLETS = 300  # 子弹总数上限
    MAX_ENEMIES = 100  # 敌人总数上限
    MAX_ENEMY_BULLETS = 200  # 敌弹上限
    MAX_FLOATING = 30  # 浮动文字上限
    MAX_SHOCKWAVES = 20  # 冲击波上限
    
    def __init__(self):
        pygame.init()
        try:
            pygame.mixer.init()
            pygame.mixer.set_num_channels(12)
        except Exception:
            pass
        self.fullscreen = False
        self.screen=pygame.display.set_mode((WIDTH,HEIGHT))
        self.game_surface = pygame.Surface((WIDTH, HEIGHT))
        # 预创建遮罩Surface，避免每帧创建
        self._overlay_150 = pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA);self._overlay_150.fill((0,0,0,150))
        self._overlay_180 = pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA);self._overlay_180.fill((0,0,0,180))
        pygame.display.set_caption('像素之翼 Pixel Wings')
        self.clock=pygame.time.Clock();self.running=True; self.show_perf=False; self.perf_fps=0; self.perf_frame=0; self.perf_timer=0
        self.state=Game.SM;self.mt=0
        self.screen_shake_timer=0; self.screen_shake_intensity=0
        self.screen_flash_color=None; self.screen_flash_timer=0
        self.slow_mo_timer=0; self.slow_mo_factor=1
        self.weather_hazards=[]; self.weather_cd=0; self.weather_kind=None; self.weather_timer=0
        self._bg_chapter_cache={}
        try:
            self.fl=pygame.font.Font(FONT_PATH,36)
            self.fs=pygame.font.Font(FONT_PATH,22)
            self.fm=pygame.font.Font(FONT_PATH,18)
            self.ft=pygame.font.Font(FONT_PATH,14)
        except: self.fl=self.fs=self.fm=self.ft=pygame.font.Font(None,22)
        self.stars=StarField();self.ps=ParticleSystem();self.sound=SoundGenerator()
        self.player=None
        self.enemies=[];self.pb=[];self.eb=[];self.shockwaves=[];self.floating=[]
        self.bullet_pool=BulletPool(200)
        self.wave=0;self.max_wave=150;self.wave_cd=0
        self.combo=0;self.combo_timer=0;self.max_combo=0
        self.ucc=[];self.ucs=0;self.upgrade_counts={}
        self.revive_timer=0;self.game_over=False;self.q_hold=0
        self.base_hp_bonus=0;self.base_obj=None
        self.drones=[]
        self.wave_started=False
        self.fighter_sel=0
    def start_game(self):
        ft=FIGHTERS[self.fighter_sel]
        self.player=Player()
        self.player.hp=ft['hp'];self.player.max_hp=ft['max_hp']
        self.player.speed=ft['speed']
        self.player.shoot_cd_max=ft['shoot_cd']
        if ft.get('pierce'): self.player.pierce=ft['pierce']
        if ft.get('freeze'): self.player.freeze=ft['freeze']
        if ft.get('big_bomb'): self.player.big_bomb=ft['big_bomb']
        if ft.get('homing'): self.player.homing=ft['homing']
        if ft.get('vampire'): self.player.vampire=ft['vampire']
        if ft.get('bounce'): self.player.bounce=ft['bounce']
        if ft.get('regen_speed'): self.player.regen_speed=ft['regen_speed']
        if ft.get('regen_amount'): self.player.regen_amount=ft['regen_amount']
        self.player.fighter_type=self.fighter_sel
        self.player.fighter_color_map=ft['color_map']
        self.player.fighter_ship=ft['ship']
        self.player.fighter_bullet_color=ft['bullet_color']
        self.base_obj=Base(bonus=self.base_hp_bonus)
        for b in self.pb: self.bullet_pool.release(b)
        for b in self.eb: self.bullet_pool.release(b)
        self.enemies=[];self.pb=[];self.eb=[];self.shockwaves=[];self.floating=[]
        self.wave=1;self.wave_cd=0;self.combo=0;self.combo_timer=0;self.max_combo=0
        self.upgrade_counts={};self.revive_timer=0;self.game_over=False
        for ak in ft.get('active',{}): self.upgrade_counts[ak]=UPGRADE_POOL.get(ak,{}).get('max',3)
        for pk in ft.get('passive_upgrades',[]): self.upgrade_counts[pk]=UPGRADE_POOL.get(pk,{}).get('max',2)
        active=dict(ft['active']);active_cds={k:0 for k in active}
        self.player.active_skills=active;self.player.active_cds=active_cds
        self.drones=[]
        self.wave_started=False;self.state=Game.SPA
        # Fighter evolution check
        self._fighter_evolution = None
        self._spawn_wave()
    def _spawn_wave(self):
        """Spawn enemies for the current wave"""
        wave_num = self.wave
        is_boss = (wave_num in BOSS_CONFIGS)
        
        if is_boss:
            boss = Boss(wave_num)
            self.enemies.append(boss)
            self.sound.play('boss')
            self.trigger_flash((255,100,0), 15); self.trigger_shake(6, 20)
        else:
            # Get composition or generate based on wave
            comp = WAVE_ENEMIES.get(wave_num)
            if not comp:
                # Generate composition for waves beyond defined ones
                available = ['grunt', 'basic']
                if wave_num >= 3: available.append('shooter')
                if wave_num >= 6: available.append('fast')
                if wave_num >= 7: available.append('tank')
                if wave_num >= 10: available.append('spread')
                if wave_num >= 12: available.append('zigzag')
                if wave_num >= 13: available.append('rusher')
                if wave_num >= 14: available.append('splitter')
                if wave_num >= 16: available.append('sniper')
                if wave_num >= 17: available.append('bomber')
                if wave_num >= 18: available.append('spiral')
                if wave_num >= 19: available.append('teleport')
                if wave_num >= 20: available.append('shield')
                if wave_num >= 21: available.append('mirror')
                if wave_num >= 22: available.append('swarm')
                if wave_num >= 23: available.append('turret')
                if wave_num >= 24: available.append('ghost')
                if wave_num >= 26: available.append('gravity')
                if wave_num >= 33: available.append('healer')
                if wave_num >= 37: available.append('parasite')
                if wave_num >= 28: available.append('iron')  # 减伤敌人
                if wave_num >= 30: available.append('immune_fb')  # 免疫冰冻击退
                if wave_num >= 32: available.append('charger')  # 冲刺敌人
                if wave_num >= 34: available.append('barrager')  # 弹幕敌人
                # Advanced enemies from wave 26+
                if wave_num >= 26: available.extend(['basic_adv', 'fast_adv', 'tank_adv'])
                if wave_num >= 30: available.extend(['spread_adv', 'shooter_adv', 'zigzag_adv'])
                if wave_num >= 35: available.extend(['sniper_adv', 'rusher_adv', 'splitter_adv'])
                if wave_num >= 40: available.extend(['bomber_adv', 'spiral_adv', 'teleport_adv'])
                if wave_num >= 45: available.extend(['shield_adv', 'healer_adv', 'mirror_adv', 'parasite_adv', 'swarm_adv', 'turret_adv', 'ghost_adv', 'gravity_adv'])
                if wave_num >= 51: available.extend(['basic_adv', 'fast_adv', 'tank_adv', 'spread_adv', 'shooter_adv', 'zigzag_adv', 'carrier', 'hacker'])
                if wave_num >= 71: available.extend(['sniper_adv', 'rusher_adv', 'splitter_adv', 'bomber_adv', 'spiral_adv', 'teleport_adv', 'leech', 'spitter'])
                if wave_num >= 101: available.extend(['shield_adv', 'healer_adv', 'mirror_adv', 'parasite_adv', 'swarm_adv', 'turret_adv', 'ghost_adv', 'gravity_adv'])
                
                count = min(5 + wave_num // 2, 25)
                comp = [(random.choice(available), 1) for _ in range(count)]
            
            for etype, cnt in comp:
                for i in range(cnt):
                    if len(self.enemies) >= Game.MAX_ENEMIES:
                        break
                    x = random.randint(40, WIDTH - 40)
                    y = -30  # 同屏同时出现
                    e = Enemy(etype, x, y, wave_num)
                    self.enemies.append(e)
        
        # Show wave name
        wn = WAVE_NAMES.get(wave_num, ('未知', ''))
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 - 50, f'第 {wave_num} 波', NEON_YELLOW, 32))
        chapter = 1 if wave_num <= 50 else (2 if wave_num <= 100 else 3)
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 - 10, wn[0], NEON_CYAN, 22))
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 + 24, f'第{chapter}章', NEON_YELLOW, 18))
        # Fighter evolution on chapter change
        if chapter >= 2 and not getattr(self, '_fighter_evolution', None):
            self._fighter_evolution = 'mk2' if chapter == 2 else 'mutant'
            ft_name = FIGHTERS[self.fighter_sel]['name']
            evo_name = f'{ft_name} Mk-II' if chapter == 2 else f'{ft_name} 异化体'
            self.player.atk += 2; self.player.max_hp += 3; self.player.hp += 3; self.player.speed += 0.5
            self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 + 50, f'进化: {evo_name}', (255,200,0), 22, 120))
            self.ps.emit(self.player.x, self.player.y, 40, (255,200,0))
        self.wave_started = True
    def handle_events(self):
        for ev in pygame.event.get():
            if ev.type==pygame.QUIT: self.running=False;return
            if ev.type==pygame.KEYDOWN:
                if ev.key==pygame.K_F11:
                    self.fullscreen = not self.fullscreen
                    if self.fullscreen:
                        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                    else:
                        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
                if self.state==Game.SM:
                    if ev.key==pygame.K_RETURN: self.state=Game.SFS;self.fighter_sel=0
                elif self.state==Game.SFS:
                    if ev.key==pygame.K_LEFT: self.fighter_sel=max(0,self.fighter_sel-1)
                    elif ev.key==pygame.K_RIGHT: self.fighter_sel=min(9,self.fighter_sel+1)
                    elif ev.key==pygame.K_RETURN: self.start_game()
                    elif ev.key==pygame.K_ESCAPE: self.state=Game.SM
                elif self.state==Game.SPA:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SPS
                elif self.state==Game.SPS:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SPA
                    elif ev.key==pygame.K_q: self.state=Game.SM;self.player=None;self.base_obj=None;self.enemies=[];self.pb=[];self.eb=[];self.drones=[]
                elif self.state==Game.SUP:
                    if ev.key==pygame.K_LEFT: self.ucs=max(0,self.ucs-1)
                    elif ev.key==pygame.K_RIGHT: self.ucs=min(len(self.ucc)-1,self.ucs+1)
                    elif ev.key==pygame.K_RETURN: self._apply_upgrade()
                elif self.state in (Game.SGO,Game.SVI):
                    if ev.key==pygame.K_RETURN: self.state=Game.SM
            if ev.type==pygame.MOUSEBUTTONDOWN and ev.button==1:
                ev.pos = self._get_mouse_pos(ev.pos)
                if self.state==Game.SPA: self._click_active(ev.pos)
                elif self.state==Game.SFS:
                    mx,my=ev.pos
                    for i in range(10):
                        col=i%5;row=i//5;cx=25+col*132;cy=90+row*310
                        if cx<=mx<=cx+122 and cy<=my<=cy+290: self.fighter_sel=i;break
                elif self.state==Game.SUP:
                    mx,my=ev.pos
                    for i,u in enumerate(self.ucc):
                        bx=(WIDTH-len(self.ucc)*170+20)//2+i*170;by=300
                        if bx<=mx<=bx+150 and by<=my<=by+180: self.ucs=i;self._apply_upgrade();break
                elif self.state in (Game.SGO,Game.SVI): self.state=Game.SM
        keys=pygame.key.get_pressed()
        if self.state==Game.SPA:
            if keys[pygame.K_q]: self.q_hold+=1
            else: self.q_hold=0
            if self.q_hold>=180: self.q_hold=0; self.start_game()
    def update(self):
        self.perf_frame += 1
        self.perf_timer += self.clock.get_time()
        if self.perf_timer >= 1000:
            self.perf_fps = self.perf_frame; self.perf_frame = 0; self.perf_timer -= 1000
        self.mt+=1;self.stars.update();self.ps.update()
        if self.screen_shake_timer > 0: self.screen_shake_timer -= 1
        if self.screen_flash_timer > 0: self.screen_flash_timer -= 1
        if self.slow_mo_timer > 0: self.slow_mo_timer -= 1
        self.floating=[f for f in self.floating if f.alive];[f.update() for f in self.floating]
        if len(self.floating) > Game.MAX_FLOATING: self.floating = self.floating[-Game.MAX_FLOATING:]
        for sw in self.shockwaves: sw.update()
        self.shockwaves=[sw for sw in self.shockwaves if sw.alive]
        if len(self.shockwaves) > Game.MAX_SHOCKWAVES: self.shockwaves = self.shockwaves[-Game.MAX_SHOCKWAVES:]
        # 天气系统(第二章开始)
        # Background music control
        if self.state==Game.SPA and self.player and self.player.alive:
            chapter = 3 if self.wave > 100 else (2 if self.wave > 50 else 1)
            is_boss = any(isinstance(e, Boss) and e.alive for e in self.enemies)
            try: self.sound.play_music(chapter, is_boss)
            except Exception as e: print(f"Music error: {e}")
        elif self.state in (Game.SGO, Game.SVI):
            try: self.sound._stop_music(); self.sound.stop_weather_sound()
            except: pass
        # Weather sound effects
        if self.state==Game.SPA and self.wave>50 and self.weather_kind:
            try: self.sound.play_weather_sound(self.weather_kind)
            except: pass
        elif hasattr(self, 'weather_kind') and not self.weather_kind:
            try: self.sound.stop_weather_sound()
            except: pass
        if self.state==Game.SPA and self.wave>50:
            chapter = 2 if self.wave<=100 else 3
            if self.weather_cd>0: self.weather_cd-=1
            if self.weather_cd<=0:
                if chapter >= 3:
                    kind = random.choice(['meteor_shower','acid_rain','lightning','solar_wind'])
                else:
                    kind = random.choice(['meteor_shower','acid_rain','solar_wind'])
                self.weather_kind=kind; self.weather_timer=random.randint(300,480); self.weather_cd=random.randint(300,480)
                wn = {'meteor_shower':'陨石雨来袭!','acid_rain':'酸雨降临!','lightning':'雷暴来袭!','solar_wind':'太阳风爆发!'}
                wc = {'meteor_shower':(255,180,60),'acid_rain':(100,255,100),'lightning':(255,255,100),'solar_wind':(255,200,255)}
                self.floating.append(FloatingText(WIDTH//2,HEIGHT//2 - 80, wn.get(kind,'天气变化!'), wc.get(kind,(255,255,255)), 26, 90))
                self.screen_flash_color = wc.get(kind, (255,255,255))
                self.screen_flash_timer = 15
            if self.weather_kind and self.weather_timer>0:
                self.weather_timer-=1
                if self.weather_kind == 'meteor_shower':
                    if self.mt%random.randint(300,360)==0:
                        side=random.choice(['top','left','right'])
                        if side=='top': x=random.randint(40,WIDTH-40); y=-30; vx=random.uniform(-1.5,1.5); vy=random.uniform(3.5,5.5)
                        elif side=='left': x=-30; y=random.randint(40,HEIGHT//2); vx=random.uniform(3.5,5.5); vy=random.uniform(1.0,3.0)
                        else: x=WIDTH+30; y=random.randint(40,HEIGHT//2); vx=random.uniform(-5.5,-3.5); vy=random.uniform(1.0,3.0)
                        dmg=15 if chapter>=3 else 10
                        self.weather_hazards.append(WeatherHazard('meteor',x,y,vx,vy,damage=dmg,life=240,size=10,color=(255,180,60)))
                elif self.weather_kind == 'acid_rain':
                    if self.mt%random.randint(40,80)==0:
                        x=random.randint(0,WIDTH); y=-10
                        self.weather_hazards.append(WeatherHazard('acid',x,y,random.uniform(-0.5,0.5),random.uniform(4,6),damage=5,life=180,size=4,color=(100,255,80)))
                elif self.weather_kind == 'lightning':
                    if self.mt%random.randint(120,200)==0:
                        x=random.randint(50,WIDTH-50)
                        self.weather_hazards.append(WeatherHazard('lightning',x,-20,0,12,damage=25 if chapter>=3 else 18,life=60,size=6,color=(255,255,100)))
                        self.screen_flash_color = (255,255,200)
                        self.screen_flash_timer = 5
                        self.sound.play('emp')
                elif self.weather_kind == 'solar_wind':
                    if self.mt%random.randint(60,120)==0:
                        y=random.randint(50,HEIGHT//2)
                        self.weather_hazards.append(WeatherHazard('solar',-30,y,random.uniform(5,8),random.uniform(-0.3,0.3),damage=8,life=200,size=8,color=(255,200,255)))
            else:
                self.weather_kind=None
            for h in self.weather_hazards:
                h.update()
                if self.player and self.player.alive and abs(h.x-self.player.x)<(h.size+12) and abs(h.y-self.player.y)<(h.size+12):
                    self.player.take_damage(h.damage); self.ps.emit(h.x,h.y,6,NEON_RED); h.alive=False
                for e in self.enemies:
                    if not e.alive: continue
                    if abs(h.x-e.x)<(h.size+getattr(e,"w",20)//2) and abs(h.y-e.y)<(h.size+getattr(e,"h",20)//2):
                        e.take_damage(h.damage); self.ps.emit(e.x,e.y,6,NEON_ORANGE); h.alive=False; break
            self.weather_hazards=[h for h in self.weather_hazards if h.alive]
            # Laser sustained fire: 3 bullets per frame at -3/0/+3 degrees, 5 seconds
            if getattr(self.player, '_laser_timer', 0) > 0:
                self.player._laser_timer -= 1
                bx = self.player.x; by = self.player.y - self.player.h // 2
                for ang_deg in [-3, 0, 3]:
                    if len(self.pb) >= Game.MAX_BULLETS: break
                    ang = math.radians(ang_deg)
                    vx = math.sin(ang) * 10; vy = -math.cos(ang) * 10
                    lb = self.gb(bx, by, vx, vy, (255,255,0), 7, self.player.atk, True)
                    lb.pierce = True; lb.pierce_count = 9999
                    self.pb.append(lb)
            # Cyber storm DOT
            if getattr(self.player, '_cyber_storm_timer', 0) > 0:
                self.player._cyber_storm_timer -= 1
                if self.mt % 30 == 0:
                    for e in self.enemies:
                        if e.alive: e.take_damage(2)
            # Corrode rain DOT
            if getattr(self.player, '_corrode_rain_timer', 0) > 0:
                self.player._corrode_rain_timer -= 1
                if self.mt % 30 == 0:
                    for e in self.enemies:
                        if e.alive:
                            e.take_damage(2)
                            e.poison_timer = max(getattr(e,'poison_timer',0), 60)
            # Time fold: slow enemy bullets
            if getattr(self.player, '_time_fold_timer', 0) > 0:
                for b in self.eb:
                    if b.alive and self.mt % 60 == 0: b.vx *= 0.8; b.vy *= 0.8
            # Corrode zone DOT
            cz = getattr(self.player, '_corrode_zone', None)
            if cz and cz.get('timer',0) > 0:
                cz['timer'] -= 1
                if self.mt % 30 == 0:
                    for e in self.enemies:
                        if e.alive and math.hypot(e.x-cz['x'],e.y-cz['y']) < cz['radius']:
                            e.take_damage(cz['dps'])
            # Time accel: atk_speed x3, speed x2
            if getattr(self.player, '_time_accel_timer', 0) > 0:
                self.player._time_accel_timer -= 1
                if self.player._time_accel_timer == 599:  # first frame only
                    self.player._orig_atk_speed = self.player.atk_speed
                    self.player._orig_speed = self.player.speed
                    self.player.atk_speed += 5
                    self.player.speed *= 2
                if self.player._time_accel_timer <= 0:
                    self.player.atk_speed = self.player._orig_atk_speed
                    self.player.speed = self.player._orig_speed
            # Drone swarm: auto turrets
            if getattr(self.player, '_drone_swarm_timer', 0) > 0:
                self.player._drone_swarm_timer -= 1
                if self.mt % 10 == 0:
                    for ang_deg in [0, 60, 120, 180, 240, 300]:
                        if len(self.pb) >= Game.MAX_BULLETS: break
                        rad = math.radians(ang_deg)
                        dx = math.cos(rad) * 100; dy = math.sin(rad) * 100
                        db = self.gb(self.player.x+int(dx), self.player.y+int(dy), 0, -8, (0,200,200), 7, self.player.atk, True)
                        self.pb.append(db)
            # Phase shift: 80% dodge
            if getattr(self.player, '_phase_shift_timer', 0) > 0:
                self.player._phase_shift_timer -= 1
                self.player._phase_shift_dodge = 0.8
                if self.player._phase_shift_timer <= 0: self.player._phase_shift_dodge = 0
            # Acid rain DOT
            if getattr(self.player, '_acid_rain_timer', 0) > 0:
                self.player._acid_rain_timer -= 1
                if self.mt % 15 == 0:
                    for e in self.enemies:
                        if e.alive: e.take_damage(3)
                    self.ps.emit(random.randint(0,WIDTH), random.randint(0,HEIGHT), 3, (100,255,0))
            # Venom cloud DOT
            if getattr(self.player, '_venom_cloud_timer', 0) > 0:
                self.player._venom_cloud_timer -= 1
                if self.mt % 20 == 0:
                    for e in self.enemies:
                        if e.alive and math.hypot(e.x-self.player.x,e.y-self.player.y) < 200:
                            e.poison_timer = max(getattr(e,'poison_timer',0), 60)
                            e.poison_dps = max(getattr(e,'poison_dps',0), 3)
            # Bio shield: damage reduce
            if getattr(self.player, '_bio_shield_timer', 0) > 0:
                self.player._bio_shield_timer -= 1
                self.player._bio_shield_active = True
                if self.player._bio_shield_timer <= 0: self.player._bio_shield_active = False
            # Flesh golem: orbiting damage
            if getattr(self.player, '_flesh_golem_timer', 0) > 0:
                self.player._flesh_golem_timer -= 1
                if self.mt % 30 == 0:
                    for e in self.enemies:
                        if e.alive and math.hypot(e.x-self.player.x,e.y-self.player.y) < 120:
                            e.take_damage(10)
                    self.ps.emit(self.player.x, self.player.y, 10, (200,50,50))
        if self.drones and self.player and self.base_obj:
            new_drones = []
            for dr in self.drones:
                dr['timer'] -= 1
                if dr['timer'] <= 0: continue
                dr['angle'] += 0.03  # orbit speed
                dr['x'] = self.player.x + int(math.cos(dr['angle']) * dr['radius'])
                dr['y'] = self.player.y + int(math.sin(dr['angle']) * dr['radius'])
                # Drone shooting: 1 bullet/sec, each drone targets different enemy
                dr['shoot_cd'] -= 1
                if dr['shoot_cd'] <= 0:
                    dr['shoot_cd'] = 60  # 1 second cooldown
                    # Find which enemies are already targeted by other drones
                    targeted = set()
                    for other_dr in self.drones:
                        if other_dr is not dr and 'target' in other_dr and other_dr['target']:
                            targeted.add(other_dr['target'])
                    # Find closest enemy to base that is not targeted
                    target = None; min_dist = float('inf')
                    for e in self.enemies:
                        if not e.alive: continue
                        if id(e) in targeted: continue
                        dist = math.hypot(e.x - self.base_obj.x, e.y - self.base_obj.y)
                        if dist < min_dist: min_dist = dist; target = e
                    # If all enemies are targeted, target closest anyway
                    if not target:
                        for e in self.enemies:
                            if not e.alive: continue
                            dist = math.hypot(e.x - self.base_obj.x, e.y - self.base_obj.y)
                            if dist < min_dist: min_dist = dist; target = e
                    # Store target for this drone
                    dr['target'] = id(target) if target else None
                    bc = getattr(self.player, 'fighter_bullet_color', NEON_CYAN)
                    if target:
                        dx = target.x - int(dr['x']); dy = target.y - int(dr['y'])
                        d = math.hypot(dx, dy)
                        if d > 0:
                            vx = dx / d * 5; vy = dy / d * 5
                            b = Bullet(int(dr['x']), int(dr['y']), vx, vy, bc, 9, 1, True)
                        else:
                            b = Bullet(int(dr['x']), int(dr['y']), 0, -5, bc, 9, 1, True)
                    else:
                        b = Bullet(int(dr['x']), int(dr['y']), 0, -5, bc, 9, 1, True)
                    if self.player.big_bomb > 0: b.explosive = True
                    if self.player.freeze > 0: b.freeze = self.player.freeze
                    if self.player.knockback > 0: b.knockback = self.player.knockback
                    if self.player.bounce > 0: b.bounce = True
                    self.pb.append(b)
                new_drones.append(dr)
            self.drones = new_drones

        if self.state not in (Game.SPA, Game.SUP): return
        # Enemies keep moving and shooting even during upgrade screen
        if self.state == Game.SUP:
            self._update_enemies_real()
            return
        if self.state!=Game.SPA: return
        
        keys=pygame.key.get_pressed()
        if self.player.alive: 
            self.player.update(keys)
            # Shooting: check space bar
            if keys[pygame.K_SPACE]:
                self._do_shooting()
            # Clone shooting: clones shoot same as player
            if self.player.clone_count > 0 and self.player.clone_timer > 0:
                if not hasattr(self.player, '_clone_shoot_cd'): self.player._clone_shoot_cd = 0
                if self.player._clone_shoot_cd > 0: self.player._clone_shoot_cd -= 1
                if self.player._clone_shoot_cd <= 0:
                    self.player._clone_shoot_cd = max(3, 30 - self.player.atk_speed)
                    bc = getattr(self.player, 'fighter_bullet_color', NEON_CYAN)
                    for cx, cy in self.player.clones:
                        b = Bullet(int(cx), int(cy), 0, -4.8, bc, 9, 1, True)
                        if self.player.pierce > 0: b.pierce = True; b.pierce_count = {1:1,2:9999,3:9999,4:9999}.get(self.player.pierce, 1); b.pierce_split = (self.player.pierce >= 2)
                        if self.player.homing > 0: b.homing = self.player.homing
                        if self.player.big_bomb > 0: b.explosive = True
                        if self.player.freeze > 0: b.freeze = self.player.freeze
                        if self.player.knockback > 0: b.knockback = self.player.knockback
                        if self.player.bounce > 0: b.bounce = True
                        if self.player.vampire > 0: b.vampire = self.player.vampire
                        if self.player.stun > 0: b.stun = self.player.stun
                        _w = self.wave; _ch = 1 if _w <= 50 else (2 if _w <= 100 else 3)
                        _uc = self.upgrade_counts
                        if _ch == 1:
                            if _uc.get('c1_armor_break',0) > 0: b.armor_break = _uc['c1_armor_break']
                            if _uc.get('c1_chain',0) > 0: b.chain = _uc['c1_chain']
                            if _uc.get('c1_mark',0) > 0: b.mark = _uc['c1_mark']
                        if _ch == 2:
                            if _uc.get('c2_gravity_field',0) > 0: b.gravity_field = _uc['c2_gravity_field']
                            if _uc.get('c2_disintegrate',0) > 0: b.disintegrate = _uc['c2_disintegrate']
                        self.pb.append(b)
            # Drone system: orbiting drones with HP
        elif not self.game_over:
            self.revive_timer+=1
            rtime=max(60,int(300*(0.65**self.player.revive_up)))  # 最低60帧=1秒
            if self.revive_timer>=rtime:
                self.player.alive=True;self.player.hp=self.player.max_hp
                self.player.x=self.base_obj.x;self.player.y=self.base_obj.y
                self.player.invincible=120;self.revive_timer=0
        
        if self.base_obj and self.base_obj.hp<=0: self.game_over=True;self.state=Game.SGO;self.sound._stop_music();self.drones=[];return
        if not self.player.alive and self.game_over: self.state=Game.SGO;return
        if self.combo_timer>0: self.combo_timer-=1
        else: self.combo=0
        
        self._update_enemies_real()
    def _update_enemies_real(self):
        # Update all enemies
        eb_new=[]
        for e in list(self.enemies):
            e.update(self.enemies, self.player)
            if isinstance(e,Boss):
                eb_new.extend(e.shoot(self.player))
                if e.should_summon()>0 and e._phase1_summon:
                    e._phase1_summon=False
                    cnt=e.should_summon()
                    for _ in range(cnt):
                        if len(self.enemies) < Game.MAX_ENEMIES:
                            ne=Enemy('basic',e.x+random.randint(-50,50),e.y+30,1)  # 固定wave=1防止HP过高
                            self.enemies.append(ne)
                summon_interval=7 if e.phase==0 else 2
                if self.mt % (summon_interval*60)==0:
                    cnt=2 if e.phase==0 else 1
                    for _ in range(cnt):
                        if len(self.enemies) < Game.MAX_ENEMIES:
                            ne=Enemy('basic',e.x+random.randint(-60,60),e.y+30,1)  # 固定wave=1防止HP过高
                            self.enemies.append(ne)
            else:
                eb=e.shoot(self.player)
                for b in eb:
                    if len(self.eb) < Game.MAX_ENEMY_BULLETS:
                        self.eb.append(b)
        for b in eb_new:
            if len(self.eb) < Game.MAX_ENEMY_BULLETS:
                self.eb.append(b)
        self.enemies=[e for e in self.enemies if e.alive]
        # Enemy-base collision (always active)
        if self.base_obj and self.base_obj.alive:
            for e in self.enemies:
                if not e.alive or isinstance(e, Boss): continue
                if e.ghost_phase: continue
                if abs(e.x - self.base_obj.x) < (e.w // 2 + self.base_obj.w // 2) and abs(e.y - self.base_obj.y) < (e.h // 2 + self.base_obj.h // 2):
                    self.base_obj.take_damage(e.contact_dmg)
                    e.take_damage(1)
                    self.ps.emit(e.x, e.y, 5, NEON_ORANGE)
                    dy = e.y - self.base_obj.y; dx = e.x - self.base_obj.x
                    l = math.hypot(dx, dy)
                    if l > 0: e.y += dy / l * 200; e.x += dx / l * 200
                    else: e.y -= 200
                    if self.base_obj.hp <= 0: self.game_over = True; self.state = Game.SGO; return
        
        # Update bullets
        for b in self.pb: b.update(self.enemies)
        dead_pb=[b for b in self.pb if not b.alive]; self.pb=[b for b in self.pb if b.alive]
        for b in dead_pb: self.bullet_pool.release(b)
        for b in self.eb: b.update(None)
        dead_eb=[b for b in self.eb if not b.alive]; self.eb=[b for b in self.eb if b.alive]
        for b in dead_eb: self.bullet_pool.release(b)
        
        self._collisions()
        
        # Update base regen
        if self.base_obj: self.base_obj.update()
        # Wave progression: when all enemies dead, show upgrade
        alive_enemies=[e for e in self.enemies if e.alive]
        if not alive_enemies and self.wave_started:
            self.wave_started=False
            self.drones=[]
            # 波次切换时清空所有子弹，防止残留子弹攻击
            for b in self.eb: self.bullet_pool.release(b)
            self.eb=[]
            for b in self.pb: self.bullet_pool.release(b)
            self.pb=[]
            # 进入升级界面前，若玩家死亡则先复活
            if self.player and not self.player.alive:
                self.player.alive=True;self.player.hp=self.player.max_hp
                self.player.invincible=120;self.revive_timer=0
            if self.wave>=self.max_wave: self.state=Game.SVI;return
            self._gen_upgrades()
    def gb(self, x, y, vx, vy, color=NEON_YELLOW, size=4, damage=1, friendly=True):
        return self.bullet_pool.get(x, y, vx, vy, color, size, damage, friendly)
    def _do_shooting(self):
        if not self.player or not self.player.alive: return
        if self.player.shoot_cd>0: return
        # 检查子弹数量上限
        if len(self.pb) >= Game.MAX_BULLETS: return
        # 30 frames = 0.5 seconds initial interval
        self.player.shoot_cd=max(6,int(self.player.shoot_cd_max*(0.85**self.player.atk_speed)))
        bx=self.player.x;by=self.player.y-self.player.h//2
        bc=getattr(self.player,'fighter_bullet_color',NEON_CYAN)
        b=self.gb(bx,by,0,-4.8,bc,_calc_bullet_size(self.player.big_shot),self.player.atk,True)
        if self.player.pierce>0: b.pierce=True; b.pierce_count={1:1,2:9999,3:9999,4:9999}.get(self.player.pierce,1); b.pierce_split=(self.player.pierce>=2)
        if self.player.homing>0: b.homing=self.player.homing
        if self.player.big_bomb>0: b.explosive=True
        if self.player.freeze>0: b.freeze=self.player.freeze
        if self.player.knockback>0: b.knockback=self.player.knockback
        if self.player.bounce>0: b.bounce=True


        if self.player.vampire>0: b.vampire=self.player.vampire
        if self.player.stun>0: b.stun=self.player.stun
        _w = self.wave; _ch = 1 if _w <= 50 else (2 if _w <= 100 else 3)
        _uc = self.upgrade_counts
        if _ch == 1:
            if _uc.get('c1_armor_break',0) > 0: b.armor_break = _uc['c1_armor_break']
            if _uc.get('c1_chain',0) > 0: b.chain = _uc['c1_chain']
            if _uc.get('c1_mark',0) > 0: b.mark = _uc['c1_mark']
        if _ch == 2:
            if _uc.get('c2_gravity_field',0) > 0: b.gravity_field = _uc['c2_gravity_field']
            if _uc.get('c2_disintegrate',0) > 0: b.disintegrate = _uc['c2_disintegrate']
        # Mutation super effects per fighter
        if self.player.mutation >= 3:
            _ft = self.player.fighter_type
            if _ft == 3:  # Frost: freeze aura around player
                if self.mt % 30 == 0:
                    for _e in self.enemies:
                        if _e.alive and not isinstance(_e, Boss) and math.hypot(_e.x-self.player.x, _e.y-self.player.y) < 120:
                            _e.freeze_timer = max(getattr(_e,'freeze_timer',0), 60)
                            _e.slow_mult = min(getattr(_e,'slow_mult',1.0), 0.3)
                            _e.slow_timer = max(getattr(_e,'slow_timer',0), 60)
            if _ft == 4:  # Flame: damage x3, explosion x3
                b.explosive = True
                b.damage = b.damage * 3
                b._big_explode = 105
            if _ft == 5:  # Storm: +50% crit + stun on hit
                b.homing = max(b.homing, 2)
                b._crit_chance = 0.5
                b._stun_hit = 120
            if _ft == 6:  # Holy: heal pulse (every 1.5s)
                if self.mt % 90 == 0:
                    self.player.hp = min(self.player.max_hp, self.player.hp + 2)
                    self.ps.emit(self.player.x, self.player.y, 15, (255,255,180))
            if _ft == 7:  # Hunter: all hits lifesteal
                b.vampire = max(b.vampire, 2)
            if _ft == 8:  # Mech: shoot x4 (stat boost only, no auto bullets)
                pass  # speed/atk boost applied in mutation init
            if _ft == 9:  # Ninja: bounce + 30 rotating bullets
                b.bounce = True
                b._ninja_spin = True
        self.pb.append(b)
        if self.player.shield_shot == 1:
            # Lv1: -20度和+20度各发射2枚子弹(4发)，无主弹
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)  # 归还到对象池
            for ang_deg in [-20, 20]:
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                for _ in range(2):
                    sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                    sb.homing = self.player.homing
                    sb.knockback = 2
                    self.pb.append(sb)
        elif self.player.shield_shot == 2:
            # Lv2: -20/0/+20度各1发(3发)，无主弹
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)  # 归还到对象池
            for ang_deg in [-20, 0, 20]:
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                sb.homing = self.player.homing
                sb.knockback = 3
                self.pb.append(sb)
        elif self.player.shield_shot >= 3:
            # Lv3: 一次发射5枚子弹，无主弹
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)  # 归还到对象池
            for ang_deg in [-24, -12, 0, 12, 24]:
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                sb.homing = self.player.homing
                sb.knockback = 3
                self.pb.append(sb)

        # Holy Baptism - fire bullets at all enemies every 2 seconds

        # 雷霆战机质变大招：射击时概率触发超级弹幕风暴，每次射击后概率+5%，触发后归0
        if getattr(self.player, 'thunder_proc_chance', 0) > 0:
            if random.randint(1, 100) <= self.player.thunder_proc_chance:
                # 直接触发一次超级弹幕风暴
                for i in range(60):
                    if len(self.pb) >= Game.MAX_BULLETS:
                        break
                    ang_deg = -45 + i * (90 / max(1, 60 - 1))
                    ang = math.radians(ang_deg)
                    vx = math.sin(ang) * 10
                    vy = -math.cos(ang) * 10
                    sb = self.gb(bx, by, vx, vy, bc, 7, self.player.atk, True)
                    self.pb.append(sb)
                self.player.thunder_proc_chance = 1
            else:
                self.player.thunder_proc_chance = min(100, self.player.thunder_proc_chance + 1)

    def _collisions(self):
        if not self.player or not self.player.alive: return
        px,py=self.player.x,self.player.y
        # Enemy bullets vs drones
        if self.drones:
            for dr in self.drones[:]:
                for b in list(self.eb):
                    if not b.alive: continue
                    if abs(b.x - dr['x']) < 13 and abs(b.y - dr['y']) < 13:
                        b.alive = False
                        dr['hp'] -= 1
                        self.ps.emit(dr['x'], dr['y'], 5, NEON_BLUE)
                        if dr['hp'] <= 0:
                            self.ps.emit(dr['x'], dr['y'], 10, NEON_ORANGE)
                            if dr in self.drones: self.drones.remove(dr)
                        break
        # Enemy bullets vs player
        for b in list(self.eb):
            if not b.alive: continue
            if abs(b.x-px)<(b.size//2+self.player.w//2) and abs(b.y-py)<(b.size//2+self.player.h//2):
                was_invincible = self.player.invincible > 0
                self.player.take_damage(1)
                if not was_invincible:
                    self.sound.play('hurt');self.ps.emit(px,py,8,NEON_RED)
                    self.trigger_flash((255,0,0), 10); self.trigger_shake(4, 8)
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(px,py-20,'-1',NEON_RED,22))
                b.alive=False;continue
            if self.base_obj:
                bx_,by_=self.base_obj.x,self.base_obj.y
                bw_,bh_=self.base_obj.w,self.base_obj.h
                if abs(b.x-bx_)<(b.size//2+bw_//2) and abs(b.y-by_)<(b.size//2+bh_//2):
                    b.alive=False
        # Player bullets vs enemies
        for b in list(self.pb):
            if not b.alive: continue
            hit_list=[]
            for e in list(self.enemies):  # 遍历副本，防止splitter/swarm分裂时修改列表
                if not e.alive: continue
                if isinstance(e,Boss) and e.invincible>0: continue
                if isinstance(e,Enemy) and e.ghost_phase: continue
                ew=e.w if not isinstance(e,Boss) else e.size
                eh=e.h if not isinstance(e,Boss) else e.size
                if abs(b.x-e.x)<(b.size//2+ew//2) and abs(b.y-e.y)<(b.size//2+eh//2):
                    hit_list.append(e)
            for e in hit_list:
                if not b.alive: break
                # Pierce Lv3+: damage doubles per pierced enemy
                eff_dmg = b.damage
                if b.pierce and self.player and getattr(self.player, 'pierce', 0) >= 3 and b.pierce_hits > 0:
                    eff_dmg = b.damage * (2 ** b.pierce_hits)
                e.take_damage(eff_dmg)
                self.sound.play('hit');self.ps.emit(e.x,e.y,8,NEON_ORANGE);self.ps.emit(e.x,e.y,4,WHITE)
                # 伤害数字反馈
                if len(self.floating) < Game.MAX_FLOATING:
                    self.floating.append(FloatingText(e.x,e.y-10,f'-{eff_dmg}',NEON_YELLOW,14))
                if b.freeze>0 and not ('immune_fb' in getattr(e, 'etype', '')):
                    freeze_dur = 150 if b.freeze==1 else 300  # Lv1:2.5s Lv2:5s
                    e.slow_mult = min(getattr(e, 'slow_mult', 1.0), 0.5 if b.freeze==1 else 0.4)
                    e.slow_timer = max(getattr(e, 'slow_timer', 0), freeze_dur)
                if b.knockback>0 and not isinstance(e,Boss) and not ('immune_fb' in getattr(e, 'etype', '')):
                    kb = getattr(b, 'knockback_px', {1:20, 2:50, 3:80}.get(b.knockback, 20))
                    e.y -= kb  # push enemy backward (upward)
                    e.x += random.uniform(-10, 10)  # slight horizontal spread
                # 子弹眩晕效果
                if getattr(b, 'stun', 0) > 0 and not isinstance(e, Boss):
                    stun_dur = {1:30, 2:90, 3:180}.get(b.stun, 30)
                    e.stun_timer = max(getattr(e, 'stun_timer', 0), stun_dur)
                if getattr(b, 'armor_break', 0) > 0 and not isinstance(e, Boss):
                    e.armor_break_timer = max(getattr(e, 'armor_break_timer', 0), {1:180,2:240,3:300}.get(b.armor_break,180))
                if getattr(b, 'mark', 0) > 0:
                    e.mark_timer = max(getattr(e, 'mark_timer', 0), {1:180,2:240,3:300}.get(b.mark,180))
                if getattr(e, 'mark_timer', 0) > 0 and getattr(b, 'mark', 0) > 0:
                    eff_dmg = int(eff_dmg * {1:1.3,2:1.5,3:1.8}.get(b.mark,1.3))
                if getattr(b, 'gravity_field', 0) > 0 and not isinstance(e, Boss):
                    gfr = {1:100,2:140,3:180}.get(b.gravity_field,100)
                    _gf_affected = 0
                    for oe in self.enemies:
                        if _gf_affected >= 10: break
                        if oe is e or not oe.alive or isinstance(oe, Boss): continue
                        if math.hypot(oe.x-e.x, oe.y-e.y) < gfr:
                            dd=math.hypot(e.x-oe.x,e.y-oe.y)
                            if dd>0: oe.x+=(e.x-oe.x)/dd*12; oe.y+=(e.y-oe.y)/dd*12
                            _gf_affected += 1
                    e.freeze_timer = max(getattr(e, 'freeze_timer', 0), 60)
                if getattr(b, 'disintegrate', 0) > 0 and not isinstance(e, Boss):
                    e.disintegrate_timer = max(getattr(e, 'disintegrate_timer', 0), {1:180,2:240,3:300}.get(b.disintegrate,180))
                    e.disintegrate_dps = max(getattr(e, 'disintegrate_dps', 0), {1:0.02,2:0.03,3:0.05}.get(b.disintegrate,0.02))
                if getattr(b, 'chain', 0) > 0:
                    chain_range = {1:120, 2:150, 3:180}.get(b.chain, 120)
                    ctl = [ce for ce in self.enemies if ce is not e and ce.alive and not isinstance(ce, Boss) and math.hypot(ce.x-e.x, ce.y-e.y) < chain_range]
                    ctl.sort(key=lambda c: math.hypot(c.x-e.x, c.y-e.y))
                    chain_targets = {1:1, 2:2, 3:3}.get(b.chain, 1)
                    for ci2, ct in enumerate(ctl[:chain_targets]):
                        ct.take_damage(max(1, b.damage // 2))
                        # Visual chain lightning effect
                        self.ps.emit(ct.x, ct.y, 10, (100,200,255))
                        self.ps.emit((e.x+ct.x)//2, (e.y+ct.y)//2, 6, (180,255,255))
                        if len(self.floating) < Game.MAX_FLOATING:
                            self.floating.append(FloatingText(ct.x, ct.y-10, f'-{max(1, b.damage//2)}', (100,200,255), 12))
                if self.upgrade_counts.get('c3_link', 0) > 0 and getattr(b, 'mark', 0) == 0:
                    llv = self.upgrade_counts['c3_link']
                    ldu = {1:240,2:300,3:360}.get(llv,240)
                    cands = [oe for oe in self.enemies if oe.alive and not isinstance(oe, Boss)]
                    cands.sort(key=lambda c: math.hypot(c.x-e.x, c.y-e.y))
                    if len(cands) >= 2:
                        a, b_ = cands[0], cands[1]
                        a.link_partner_id = id(b_); b_.link_partner_id = id(a)
                        a.link_timer = max(getattr(a,'link_timer',0), ldu); b_.link_timer = max(getattr(b_,'link_timer',0), ldu)
                        a._link_level = llv; b_._link_level = llv; a._link_ref = cands; b_._link_ref = cands
                # Storm mutation: crit + stun
                if getattr(b, '_crit_chance', 0) > 0:
                    if random.random() < b._crit_chance:
                        eff_dmg = eff_dmg * 2
                        self.ps.emit(e.x, e.y, 12, (255,255,0))
                        if len(self.floating) < Game.MAX_FLOATING:
                            self.floating.append(FloatingText(e.x, e.y-20, '\u66b4\u51fb!', (255,255,0), 18, 30))
                if getattr(b, '_stun_hit', 0) > 0 and not isinstance(e, Boss):
                    e.stun_timer = max(getattr(e, 'stun_timer', 0), b._stun_hit)
                    e.freeze_timer = max(getattr(e, 'freeze_timer', 0), b._stun_hit)
                if b.explosive:
                    max_r = getattr(b, '_big_explode', 0) or 50  # Flame mutation: 105px, default 50px
                    if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                        sw=Shockwave(b.x,b.y,max_r,NEON_ORANGE,max(1,b.damage//2),damage=b.damage)
                        self.shockwaves.append(sw)
                    self.ps.emit(b.x, b.y, 15, NEON_ORANGE)
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(b.x, b.y-20, '爆炸!', NEON_ORANGE, 14, 20))
                # Mutation Hunter: heal on every hit
                if b.vampire > 0 and self.player.mutation >= 3 and self.player.fighter_type == 7:
                    _heal = max(1, int(eff_dmg * 0.3))
                    self.player.hp = min(self.player.max_hp, self.player.hp + _heal)
                if b.vampire>0 and not e.alive:
                    heal = int(self.player.max_hp * (0.03 if b.vampire==1 else 0.06))
                    self.player.hp=min(self.player.max_hp,self.player.hp+heal)
                    if getattr(self.player, '_devour_evo', False) and not e.alive:
                        lv = self.player.active_skills.get('a_devour_evo', 1)
                        self.player.atk += lv
                if not e.alive:
                    self.combo+=1;self.combo_timer=120
                    if self.combo>self.max_combo: self.max_combo=self.combo
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(e.x,e.y-15,'+1',NEON_GREEN))
                    if 'splitter' in e.etype:
                        for _ in range(2):
                            if len(self.enemies) < Game.MAX_ENEMIES:
                                ne=Enemy('basic',e.x+random.randint(-20,20),e.y,self.wave)
                                ne.hp=1;ne.max_hp=1;self.enemies.append(ne)
                    elif 'swarm' in e.etype:
                        for _ in range(3):
                            if len(self.enemies) < Game.MAX_ENEMIES:
                                ne=Enemy('basic',e.x+random.randint(-25,25),e.y,self.wave)
                                ne.hp=1;ne.max_hp=1;self.enemies.append(ne)
                # Pierce handling
                if b.pierce:
                    # Pierce split (level 2+): spawn 2 bullets on each pierce
                    if getattr(b, 'pierce_split', False):
                        for ang_deg in [-20, 20]:
                            rad = math.radians(ang_deg)
                            nvx = math.sin(rad) * 7; nvy = -math.cos(rad) * 7
                            if len(self.pb) < Game.MAX_BULLETS:
                                nb = Bullet(e.x, e.y, nvx, nvy, (0, 255, 200), 9, b.damage, True)
                                nb.pierce = True; nb.pierce_count = 9999; nb.pierce_split = False
                                if self.player and self.player.homing > 0: nb.homing = self.player.homing
                                self.pb.append(nb)
                    b.pierce_hits += 1
                    b.pierce_count -= 1
                    if b.pierce_count <= 0: b.pierce = False
                else:
                    b.alive = False
                # Bounce: spawn bullets on hit
                if getattr(b, 'bounce', False):
                    bounce_lv = self.player.bounce if self.player else 1
                    half_dmg = max(1, b.damage // 2)
                    if getattr(b, '_ninja_spin', False):
                        # Ninja mutation: 30 rotating bullets
                        for i2 in range(30):
                            if len(self.pb) >= Game.MAX_BULLETS: break
                            angle = i2 * (360 / 30)
                            rad = math.radians(angle)
                            nvx = math.cos(rad) * 7; nvy = math.sin(rad) * 7
                            nb = Bullet(e.x, e.y, nvx, nvy, (200,100,255), 9, half_dmg, True)
                            nb.bounce = False
                            if self.player and self.player.homing > 0: nb.homing = self.player.homing
                            self.pb.append(nb)
                    else:
                        count = {1:4, 2:8, 3:12}.get(bounce_lv, 4)
                        for i2 in range(count):
                            if len(self.pb) >= Game.MAX_BULLETS: break
                            angle = i2 * (360 / count) + 45  # Lv1: 45/135/225/315 diagonal X
                            rad = math.radians(angle)
                            nvx = math.cos(rad) * 8; nvy = math.sin(rad) * 8
                            nb = Bullet(e.x, e.y, nvx, nvy, NEON_CYAN, 9, half_dmg, True)
                            nb.bounce = False
                            if self.player and self.player.homing > 0: nb.homing = self.player.homing
                            self.pb.append(nb)
        # Shockwaves vs enemies
        for sw in self.shockwaves:
            for e in self.enemies:
                if not e.alive: continue
                if isinstance(e, Boss): continue
                if id(e) in sw.hit_enemies: continue
                if sw.hit_test(e.x,e.y,e.w,e.h):
                    dmg=max(1,sw.damage);e.take_damage(dmg)
                    sw.hit_enemies.add(id(e))
        # Player bullets vs enemy bullets
        for b in list(self.pb):
            if not b.alive: continue
            # Meteor bullets (from a_meteor) ignore enemy bullet cancellation
            is_meteor = getattr(b, 'meteor', False)
            for eb in list(self.eb):
                if not eb.alive: continue
                if abs(b.x-eb.x)<(b.size//2+eb.size//2) and abs(b.y-eb.y)<(b.size//2+eb.size//2):
                    if is_meteor:
                        eb.alive=False  # meteor destroys enemy bullet but passes through
                    elif b.pierce and b.pierce_count>0:
                        b.pierce_count-=1;eb.alive=False
                        if b.pierce_count <= 0: b.pierce = False
                    elif b.bounce: eb.alive=False
                    else: b.alive=False;eb.alive=False
                    self.ps.emit(b.x,b.y,4,WHITE);break
        # 暗影冲刺伤害和击退
        if getattr(self.player, 'dash_timer', 0) > 0:
            if not hasattr(self.player, '_dash_hit_set'):
                self.player._dash_hit_set = set()
            for e in self.enemies:
                if not e.alive: continue
                if isinstance(e, Boss): continue
                if id(e) in self.player._dash_hit_set: continue
                if abs(e.x - px) < (e.w // 2 + self.player.w // 2 + 10) and abs(e.y - py) < (e.h // 2 + self.player.h // 2 + 10):
                    e.take_damage(1)
                    self.player._dash_hit_set.add(id(e))
                    # 击退50像素
                    dx = e.x - px; dy = e.y - py
                    d = math.hypot(dx, dy)
                    if d > 0:
                        e.x += dx / d * 50; e.y += dy / d * 50
        # Enemies vs player and base
        for e in self.enemies:
            if not e.alive: continue
            if isinstance(e,Boss): continue
            if e.ghost_phase: continue
            if abs(e.x-px)<(e.w//2+self.player.w//2) and abs(e.y-py)<(e.h//2+self.player.h//2):
                if self.player.take_damage(e.contact_dmg):
                    self.sound.play('hurt')
                # 碰撞眩晕: 根据敌人种类区分持续时间(60fps)
                stun_durations = {
                    'grunt': 6, 'basic': 6, 'fast': 12, 'tank': 6,
                    'spread': 12, 'shooter': 12, 'zigzag': 18, 'sniper': 18,
                    'rusher': 6, 'splitter': 12, 'bomber': 12, 'spiral': 18,
                    'teleport': 24, 'shield': 12, 'healer': 24, 'mirror': 18,
                    'parasite': 18, 'swarm': 6, 'turret': 12, 'ghost': 24,
                    'gravity': 12,
                    'carrier': 6, 'hacker': 18, 'leech': 12, 'spitter': 12,
                }
                stun_dur = stun_durations.get(e.etype, 6)
                e.stun_timer = max(e.stun_timer, stun_dur)
    def _gen_upgrades(self):
        # Categorize available upgrades
        basic_pool = []
        passive_pool = []
        active_pool = []
        for uid, u in UPGRADE_POOL.items():
            cat = u.get('category', 'basic')
            cnt = self.upgrade_counts.get(uid, 0)
            max_lv = u.get('max', 999)
            if cnt >= max_lv: continue
            if cat == 'basic':
                chapter = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
                if uid in ('damage_reduce','resist_expand') and chapter < 2: continue
                basic_pool.append((uid, u))
            elif cat == 'passive':
                if cnt == 0: passive_pool.append((uid, u))  # First time: always available
                elif cnt < max_lv and random.random() < 0.50: passive_pool.append((uid, u))  # Upgraded but not maxed: 50% chance
            elif cat == 'active':
                chapter = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
                ch2_skills = {'a_railgun','a_plasma_turret','a_quantum_shield','a_emp_pulse','a_tactical_drones','a_energy_overload','a_time_fold','a_magnetic_storm','a_antimatter_bomb','a_holo_decoy'}
                ch3_skills = {'a_toxic_spit','a_bio_missile','a_spine_burst','a_parasite_spore','a_devour_evo','a_corrode_zone','a_toxic_bomb','a_bio_armor','a_hive_spawn','a_alien_split'}
                if uid in ch2_skills and chapter < 2: continue
                if uid in ch3_skills and chapter < 3: continue
                active_pool.append((uid, u))
            elif cat == 'ultimate':
                chapter = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
                ch2_ult = {'u_orbital_laser','u_orbital_bomb','u_cyber_storm','u_quantum_annihil','u_overclock_barrage','u_plasma_array','u_time_freeze','u_emp_annihil','u_shield_matrix','u_fusion_strike'}
                ch3_ult = {'u_hive_summon','u_abyss_devour','u_bloodvine_frenzy','u_spore_storm','u_corrode_rain','u_gene_surge','u_swarm_tide','u_toxin_nova','u_evo_fury','u_doomsday_bio'}
                if uid in ch2_ult and chapter < 2: continue
                if uid in ch3_ult and chapter < 3: continue
                active_pool.append((uid, u))
            elif cat == 'mutation':
                if uid == 'mutation_1' and self.player.mutation < 1:
                    if random.random() < 0.15: active_pool.append((uid, u))
                elif uid == 'mutation_2' and self.player.mutation >= 1 and self.player.mutation < 2:
                    if random.random() < 0.03: active_pool.append((uid, u))
                elif uid == 'mutation_3' and self.player.mutation >= 2 and self.player.mutation < 3:
                    if random.random() < 0.01: active_pool.append((uid, u))  # 质变词条加入主动技能池
            elif cat == 'chapter_skill':
                chapter = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
                if uid.startswith('c1_') or uid in ('u_chain_storm',): ch_req = 1
                elif uid.startswith('c2_') or uid in ('u_rift_overload','u_quantum_echo','u_phase_cannon','u_gravity_crush','u_plasma_wave','u_quantum_split','u_time_accel','u_emp_field','u_drone_swarm','u_laser_grid','u_shock_pulse','u_phase_shift','u_fusion_core'): ch_req = 2
                elif uid in ('u_plague_nexus','u_hive_mind','u_time_rot','u_acid_rain','u_spore_burst','u_tentacle_grasp','u_bio_shield','u_venom_cloud','u_parasite_bomb','u_mutagen_wave','u_root_trap','u_flesh_golem','u_organism_nova'): ch_req = 3
                else: ch_req = 3
                if chapter < ch_req: continue
                active_pool.append((uid, u))

        # Pick 3 upgrades with probability: 50% basic, 40% passive, 10% active
        pool = []
        for _ in range(20):  # Generate more to ensure 3 unique
            r = random.random()
            if r < 0.10 and active_pool:
                pool.append(random.choice(active_pool))
            elif r < 0.50 and passive_pool:
                pool.append(random.choice(passive_pool))
            elif basic_pool:
                pool.append(random.choice(basic_pool))
            elif passive_pool:
                pool.append(random.choice(passive_pool))
            elif active_pool:
                pool.append(random.choice(active_pool))
        # Remove duplicates
        seen = set()
        unique_pool = []
        for item in pool:
            if item[0] not in seen:
                seen.add(item[0])
                unique_pool.append(item)
        pool = unique_pool
        if not pool:
            pool = [(uid, u) for uid, u in UPGRADE_POOL.items() if u.get('category') == 'basic']
        self.ucc = [u for _, u in pool[:3]]
        self.ucs = 0
        self.state = Game.SUP
        # 30% chance to replace one option with refresh
        if random.random() < 0.30 and len(self.ucc) > 0:
            refresh_option = {'name': '刷新词条', 'desc': '重新随机所有加成选项', 'category': 'refresh', 'cost': 0}
            self.ucc[random.randint(0, len(self.ucc)-1)] = refresh_option
    def _apply_upgrade(self):
        if not self.ucc or self.ucs>=len(self.ucc): return
        u=self.ucc[self.ucs];uname=u['name']
        # Handle refresh option
        if u.get('category') == 'refresh':
            self._gen_upgrades()
            return
        # Find the uid (English key) for this upgrade
        uid_key = None
        for k, v in UPGRADE_POOL.items():
            if v.get('name') == uname:
                uid_key = k
                break
        if uid_key:
            self.upgrade_counts[uid_key] = self.upgrade_counts.get(uid_key, 0) + 1
        cat=u.get('category','basic')
        if cat=='basic':
            if '移动速度' in uname: self.player.speed+=0.5
            elif '攻击速度' in uname or '攻速' in uname: self.player.atk_speed+=1
            elif '攻击力' in uname: self.player.atk += max(1, round(self.player.atk * 0.5))
            elif '复活' in uname: self.player.revive_up+=1
            elif '玩家血量' in uname: self.player.max_hp+=1;self.player.hp+=1
            elif '玩家回血速' in uname: self.player.regen_speed+=1
            elif '玩家回血量' in uname: self.player.regen_amount+=1
            elif '子弹' in uname or '大' in uname: self.player.big_shot = getattr(self.player, 'big_shot', 0) + 1
            elif '基地血量' in uname:
                if self.base_obj:
                    self.base_obj.max_hp+=5;self.base_obj.hp=min(self.base_obj.max_hp,self.base_obj.hp+5)
            elif '基地回血速' in uname:
                if self.base_obj: self.base_obj.regen_speed+=1
            elif '科技护甲' in uname: self.player.damage_reduce_pct=min(0.8, self.player.damage_reduce_pct+0.10)
            elif '护盾涂层' in uname: self.player.damage_reduce_pct=min(0.8, self.player.damage_reduce_pct+0.05)
            elif '基地回血量' in uname:
                if self.base_obj: self.base_obj.regen_amount+=1
        elif cat=='passive':
            if '穿透' in uname: self.player.pierce=min(4,self.player.pierce+1)
            elif '追踪' in uname or '跟踪' in uname: self.player.homing=min(3,self.player.homing+1)
            elif '弹幕' in uname: self.player.shield_shot=min(3,self.player.shield_shot+1)
            elif '爆炸' in uname: self.player.big_bomb=min(3,self.player.big_bomb+1)
            elif '吸血' in uname: self.player.vampire=min(3,self.player.vampire+1)
            elif '冰冻' in uname or '冷冻' in uname: self.player.freeze=min(3,self.player.freeze+1)
            elif '击退' in uname: self.player.knockback=min(3,self.player.knockback+1)
            elif '眩晕' in uname: self.player.stun=min(3,self.player.stun+1)
            elif '弹弹' in uname: self.player.bounce=min(3,self.player.bounce+1)
        elif cat=='active':
            uid_key=None
            for k,v in UPGRADE_POOL.items():
                if v.get('name')==uname: uid_key=k;break
            if uid_key:
                cur_lv = self.player.active_skills.get(uid_key, 0)
                max_lv = UPGRADE_POOL[uid_key].get('max', 1)
                if cur_lv < max_lv:
                    self.player.active_skills[uid_key] = cur_lv + 1
                    self.player.active_cds[uid_key] = 0
                    if uid_key not in self.player.active_cds: self.player.active_cds[uid_key] = 0
        elif cat=='chapter_skill':
            if uid_key:
                # Passive chapter skills (c1_, c2_, c3_) - apply passive effects
                if uid_key == 'c1_chain': pass  # applied via bullet attr
                elif uid_key == 'c1_armor_break': pass  # applied via bullet attr
                elif uid_key == 'c1_mark': pass  # applied via bullet attr
                elif uid_key == 'c2_gravity_field': pass  # applied via bullet attr
                elif uid_key == 'c2_disintegrate': pass  # applied via bullet attr
                elif uid_key == 'c3_link': pass  # applied via collision
                # Ultimate chapter skills (u_) - add to active_skills for HUD + activation
                elif uid_key.startswith('u_'):
                    cur_lv = self.player.active_skills.get(uid_key, 0)
                    max_lv = UPGRADE_POOL[uid_key].get('max', 1)
                    if cur_lv < max_lv:
                        self.player.active_skills[uid_key] = cur_lv + 1
                if uid_key not in self.player.active_cds: self.player.active_cds[uid_key] = 0
        elif cat=='mutation':
            ft = self.player.fighter_type
            if uid_key == 'mutation_1':
                # Stage 1: Per-fighter stat boosts
                self.player.mutation = 1
                self.player.active_skills['mutation'] = 1
                if ft == 0:  # Thunder: shoot x2
                    self.player.shoot_cd_max = max(6, self.player.shoot_cd_max // 2)
                elif ft == 1:  # Shadow: pierce+1 atk+1
                    self.player.pierce = min(4, self.player.pierce + 1)
                    self.player.atk += 1
                elif ft == 2:  # Heavy: damage reduce +10% atk+1
                    self.player.damage_reduce_pct = min(0.8, self.player.damage_reduce_pct + 0.1)
                    self.player.atk += 1
                elif ft == 3:  # Frost: freeze+1 atk+1
                    self.player.freeze = min(3, self.player.freeze + 1)
                    self.player.atk += 1
                elif ft == 4:  # Flame: big_bomb+1 atk+1
                    self.player.big_bomb = min(3, self.player.big_bomb + 1)
                    self.player.atk += 1
                elif ft == 5:  # Storm: homing+1 pierce+1
                    self.player.homing = min(3, self.player.homing + 1)
                    self.player.pierce = min(4, self.player.pierce + 1)
                elif ft == 6:  # Holy: regen+2 kb+1
                    self.player.regen_speed += 2
                    self.player.regen_amount += 1
                    self.player.knockback = min(3, self.player.knockback + 1)
                elif ft == 7:  # Hunter: vampire+1 speed+0.5
                    self.player.vampire = min(3, self.player.vampire + 1)
                    self.player.speed += 0.5
                elif ft == 8:  # Mech: shoot x2 atk+1
                    self.player.shoot_cd_max = max(6, self.player.shoot_cd_max // 2)
                    self.player.atk += 1
                elif ft == 9:  # Ninja: bounce=1 pierce+1
                    self.player.bounce = max(self.player.bounce, 1)
                    self.player.pierce = min(4, self.player.pierce + 1)
            elif uid_key == 'mutation_2':
                # Stage 2: Universal shoot x3 damage x3
                self.player.mutation = 2
                self.player.shoot_cd_max = max(6, self.player.shoot_cd_max // 3)
                self.player.atk *= 3
            elif uid_key == 'mutation_3':
                # Stage 3: Unique super effects per fighter (2x stage 1)
                self.player.mutation = 3
                if ft == 0:  # Thunder: 1% proc +1% per shot
                    self.player.thunder_proc_chance = 1
                elif ft == 1:  # Shadow: pierce+2 atk+2 + 50% dodge
                    self.player.pierce = min(4, self.player.pierce + 2)
                    self.player.atk += 2
                elif ft == 2:  # Heavy: damage reduce +20% regen+3 atk+1
                    self.player.damage_reduce_pct = min(0.8, self.player.damage_reduce_pct + 0.2)
                    self.player.regen_speed += 3
                    self.player.regen_amount += 2
                    self.player.atk += 1
                elif ft == 3:  # Frost: freeze+2 atk+1 + freeze aura
                    self.player.freeze = min(3, self.player.freeze + 2)
                    self.player.atk += 1
                elif ft == 4:  # Flame: big_bomb+2 atk+2
                    self.player.big_bomb = min(3, self.player.big_bomb + 2)
                    self.player.atk += 2
                elif ft == 5:  # Storm: homing+2 pierce+1
                    self.player.homing = min(3, self.player.homing + 2)
                    self.player.pierce = min(4, self.player.pierce + 1)
                elif ft == 6:  # Holy: regen+4 kb+2 atk+1
                    self.player.regen_speed += 4
                    self.player.regen_amount += 3
                    self.player.knockback = min(3, self.player.knockback + 2)
                    self.player.atk += 1
                elif ft == 7:  # Hunter: vampire+2 speed+1 atk+2
                    self.player.vampire = min(3, self.player.vampire + 2)
                    self.player.speed += 1.0
                    self.player.atk += 2
                elif ft == 8:  # Mech: shoot x2 (on top of stage 2) atk+2
                    self.player.shoot_cd_max = max(6, self.player.shoot_cd_max // 2)
                    self.player.atk += 2
                elif ft == 9:  # Ninja: bounce=3 pierce+1 atk+1
                    self.player.bounce = 3
                    self.player.pierce = min(4, self.player.pierce + 1)
                    self.player.atk += 1
        self.sound.play('upgrade')
        self.trigger_flash((0,255,100), 8)
        self.ucc=[];self.ucs=0;self.state=Game.SPA
        self.wave+=1;self._spawn_wave()
    def _click_active(self,pos):
        if not self.player or not self.player.alive: return
        mx,my=pos;skills=[k for k,v in self.player.active_skills.items() if v>0 and k!='mutation']
        if not skills: return
        bw=50;gap=5;total=len(skills)*(bw+gap)-gap
        sx=WIDTH//2-total//2;sy=HEIGHT-65
        for i,sk in enumerate(skills):
            bx=sx+i*(bw+gap)
            if bx<=mx<=bx+bw and sy<=my<=sy+bw: self._activate(sk);break
    def _ch_lock(self, sk, req_ch):
        _w_ch = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
        if _w_ch != req_ch:
            self.floating.append(FloatingText(self.player.x, self.player.y-40, '\u7ae0\u8282\u9501\u5b9a', (150,150,150), 14, 30))
            self.player.active_cds[sk] = 30
            return False
        return True
    def _activate(self,sk):
        if self.player.active_cds.get(sk,0)>0: return
        cd_map={'a_shield':1200,'a_bomb':1800,'a_slow':1500,
                'a_beam':900,'a_dash':480,'a_magnet':1200,
                'a_drone':1200,'a_heal':720,
                'a_freeze_zone':1500,'a_meteor':1800,'a_tornado':1200,
                'a_holy_baptism':1800,'a_shadow_drain':900,'a_mech_storm':1800,
                'a_shadow_clone':1500,
                'a_railgun':1200,'a_plasma_turret':1500,'a_toxic_spit':720,'a_bio_missile':1080,
                'a_quantum_shield':1500,'a_emp_pulse':1200,'a_tactical_drones':1500,'a_energy_overload':1800,
                'a_time_fold':1200,'a_magnetic_storm':1080,'a_antimatter_bomb':2100,'a_holo_decoy':1200,
                'a_spine_burst':900,'a_parasite_spore':720,'a_devour_evo':600,'a_corrode_zone':1080,
                'a_toxic_bomb':900,'a_bio_armor':1500,'a_hive_spawn':1200,'a_alien_split':1320,
                'u_orbital_laser':3600,'u_orbital_bomb':3600,'u_cyber_storm':3600,'u_quantum_annihil':3600,
                'u_overclock_barrage':3600,'u_plasma_array':3600,'u_time_freeze':3600,'u_emp_annihil':3600,
                'u_shield_matrix':5400,'u_fusion_strike':5400,
                'u_hive_summon':3600,'u_abyss_devour':3600,'u_bloodvine_frenzy':3600,'u_spore_storm':3600,
                'u_corrode_rain':3600,'u_gene_surge':3600,'u_swarm_tide':3600,'u_toxin_nova':3600,
                'u_evo_fury':5400,'u_doomsday_bio':5400,
                'u_chain_storm':3600,
                'u_rift_overload':3600,'u_quantum_echo':3600,'u_phase_cannon':3600,'u_gravity_crush':3600,'u_plasma_wave':3600,'u_quantum_split':3600,'u_time_accel':3600,'u_emp_field':3600,'u_drone_swarm':3600,'u_laser_grid':3600,'u_shock_pulse':3600,'u_phase_shift':3600,'u_fusion_core':5400,
                'u_plague_nexus':3600,'u_hive_mind':3600,'u_time_rot':3600}
        # 弹幕风暴冷却: Lv1=20s, Lv2=15s, Lv3=10s
        if sk == 'a_barrage':
            lv = self.player.active_skills.get(sk, 1)
            cd = [1200, 900, 600][max(0, min(lv-1, 2))]
            self.player.active_cds[sk] = cd
        # 冲刺冷却: Lv1=20s, Lv2=18s, Lv3=16s
        elif sk == 'a_dash':
            lv = self.player.active_skills.get(sk, 1)
            cd = 1200 - (lv - 1) * 120  # 每级减2秒
            self.player.active_cds[sk] = cd
        else:
            self.player.active_cds[sk]=cd_map.get(sk,900)
        # 龙卷风冷却: Lv1=20s, Lv2=20s, Lv3=15s
        if sk == 'a_tornado':
            lv = self.player.active_skills.get(sk, 1)
            cd = 900 if lv >= 3 else 1200  # Lv1-2:20s, Lv3:15s
            self.player.active_cds[sk] = cd
        if sk=='a_shield':
            lv = self.player.active_skills.get(sk, 1)
            shield_dur = (300 + (lv - 1) * 300)  # Lv1:5s, Lv2:10s, Lv3:15s
            shield_cd = (2400 - (lv - 1) * 300)  # Lv1:40s, Lv2:35s, Lv3:30s
            self.player.invincible = max(self.player.invincible, shield_dur)
            self.player.active_cds[sk] = shield_cd
        elif sk=='a_bomb':
            lv = self.player.active_skills.get(sk, 1)
            bomb_dmg = 15 + (lv - 1) * 10  # Lv1:15, Lv2:25, Lv3:35
            for e in self.enemies:
                if e.alive:
                    if isinstance(e, Boss): e.take_damage(bomb_dmg)
                    else: e.alive=False;self.ps.emit(e.x,e.y,8,NEON_ORANGE)
            for b in self.eb: self.bullet_pool.release(b)
            self.eb.clear();self.sound.play('explosion')
            self.trigger_flash((255,200,0), 6); self.trigger_shake(5, 10)
        elif sk=='a_slow':
            lv = self.player.active_skills.get(sk, 1)
            slow_dur = 300 + (lv - 1) * 120  # Lv1:5s, Lv2:7s, Lv3:9s
            slow_mult = max(0.1, 0.3 - (lv - 1) * 0.1)  # Lv1:0.3, Lv2:0.2, Lv3:0.1
            for e in self.enemies:
                if e.alive: e.slow_mult=slow_mult;e.slow_timer=max(getattr(e,'slow_timer',0),slow_dur)
        elif sk=='a_beam':
            lv = self.player.active_skills.get(sk, 1)
            beam_dmg = 10 + (lv - 1) * 5  # Lv1:10, Lv2:15, Lv3:20
            for e in self.enemies:
                if e.alive and abs(e.x-self.player.x)<60 and e.y < self.player.y: e.take_damage(beam_dmg)
        elif sk=='a_barrage':
            lv = self.player.active_skills.get('a_barrage', 1)
            base_dmg = 1 + lv
            bc = getattr(self.player, 'fighter_bullet_color', NEON_CYAN)
            bullet_count = 60 if self.player.mutation >= 3 else 30  # 超级弹幕风暴60发
            for i in range(bullet_count):
                if len(self.pb) >= Game.MAX_BULLETS: break
                ang_deg = -45 + i * (90 / max(1, bullet_count - 1))  # 防止除零
                ang = math.radians(ang_deg)
                spd = 10
                lb = Bullet(self.player.x, self.player.y - 15, math.sin(ang)*spd, -math.cos(ang)*spd, bc, 6, base_dmg, True)
                self.pb.append(lb)
        elif sk=='a_dash':
            # 暗影冲刺: 移速x5
            lv = self.player.active_skills.get('a_dash', 1)
            duration = (120 + (lv - 1) * 60)  # Lv1:2s, Lv2:3s, Lv3:4s
            self.player.dash_timer = duration
            self.player.dash_orig_speed = self.player.speed
            self.player.speed = self.player.speed * 5
            self.player.invincible = duration
            self.player._dash_hit_set = set()  # 重置命中记录
        elif sk=='a_magnet':
            self.player.magnet_timer = 300  # 5 seconds
            # Freeze all enemies and move them to center
            for e in self.enemies:
                if e.alive:
                    if isinstance(e, Boss): continue
                    e.frozen = 300  # Freeze for 5 seconds
                    e.target_x = WIDTH // 2
                    e.target_y = HEIGHT // 2
            for b in self.eb:
                if b.alive:
                    dx=self.player.x-b.x;dy=self.player.y-b.y;l=math.hypot(dx,dy)
                    if l>0: b.vx+=dx/l*2;b.vy+=dy/l*2
        elif sk=='a_drone':
            lv = self.player.active_skills.get(sk, 1)
            drone_count = 2 + (lv - 1)  # Lv1:2, Lv2:3, Lv3:4
            for i in range(drone_count):
                angle = i * (2 * math.pi / drone_count)
                self.drones.append({
                    'angle': angle,
                    'hp': 3,
                    'max_hp': 3,
                    'radius': 50,
                    'shoot_cd': 0,
                    'timer': 480, 'max_timer': 480,
                    'x': 0, 'y': 0,
                })
        elif sk=='a_heal':
            lv = self.player.active_skills.get(sk, 1)
            heal_amt = 3 + (lv - 1) * 2  # Lv1:3, Lv2:5, Lv3:7
            self.player.hp=min(self.player.max_hp, self.player.hp + heal_amt)
        # ---- 冰冻领域: freeze all enemies for 5 seconds ----
        elif sk=='a_freeze_zone':
            lv = self.player.active_skills.get(sk, 1)
            freeze_dur = [180, 300, 480][max(0, min(lv-1, 2))]  # Lv1:3s, Lv2:5s, Lv3:8s
            for e in self.enemies:
                if e.alive: e.freeze_timer=max(getattr(e,'freeze_timer',0),freeze_dur)
            self.ps.emit(self.player.x,self.player.y,30,(100,200,255),speed_range=(2,6),life_range=(30,60))
            self.floating.append(FloatingText(self.player.x,self.player.y-30,'冰冻领域',(100,200,255),24,60))
        # ---- 陨石雨: from base, random X, going up ----
        elif sk=='a_meteor':
            if not self.base_obj: return
            lv = self.player.active_skills.get(sk, 1)
            count = 20 + (lv - 1) * 10  # Lv1:20, Lv2:30, Lv3:40
            meteor_dmg = 2
            by = self.base_obj.y - 20
            for i in range(count):
                if len(self.pb) >= Game.MAX_BULLETS: break
                mx = random.randint(20, WIDTH - 20)
                spd = random.uniform(3, 6)
                b = Bullet(mx, by, random.uniform(-0.3, 0.3), -spd, NEON_RED, 20, meteor_dmg, True)
                b.pierce = True
                b.pierce_count = 1
                b.meteor = True
                self.pb.append(b)
            self.sound.play('explosion')
        # ---- 龙卷风: Lv1 every 20px CD20s, Lv2 every 15px CD20s, Lv3 every 15px CD15s ----
        elif sk=='a_tornado':
            if not self.base_obj: return
            lv = self.player.active_skills.get(sk, 1)
            tornado_kb = {1:10, 2:25, 3:50}.get(lv, 10)  # Lv1:10px, Lv2:25px, Lv3:50px
            tornado_interval = 1 if (self.player.fighter_type == 5 and self.player.mutation >= 3) else (20 if lv <= 1 else 15)  # Storm??:1px, Lv1:20px, Lv2+:15px
            base_y = self.base_obj.y - 20
            for px in range(0, WIDTH, tornado_interval):
                if len(self.pb) >= Game.MAX_BULLETS: break
                b = Bullet(px, base_y, 0, -6, NEON_GREEN, 9, 1, True)
                b.knockback = 1  # 使用击退系统
                b.knockback_px = tornado_kb  # 自定义击退像素
                b.pierce = True
                b.pierce_count = 9999
                self.pb.append(b)
        # ---- 圣光洗礼: fire bullets at all enemies every 2 seconds ----
        elif sk=='a_holy_baptism':
            lv = self.player.active_skills.get(sk, 1)
            repeat_count = lv * 3  # Lv1:3次, Lv2:6次, Lv3:9次
            for _ in range(repeat_count):
                for e in self.enemies:
                    if not e.alive: continue
                    if isinstance(e, Boss): continue
                    e.take_damage(1)
                    # 击退10像素
                    dx = e.x - self.player.x; dy = e.y - self.player.y
                    d = math.hypot(dx, dy)
                    if d > 0:
                        e.x += dx / d * 10; e.y += dy / d * 10
            self.player.hp = self.player.max_hp
            self.ps.emit(self.player.x,self.player.y,30,(255,255,180),speed_range=(2,5),life_range=(30,60))
        # ---- 暗影吸血: damage all enemies, heal for total damage ----
        elif sk=='a_shadow_drain':
            total_dmg=0
            lv = self.player.active_skills.get(sk, 1)
            dmg = [3, 5, 8][max(0, min(lv-1, 2))]
            for e in self.enemies:
                if e.alive:
                    e.take_damage(dmg);total_dmg+=dmg
                    self.ps.emit(e.x,e.y,8,NEON_RED,speed_range=(2,4),life_range=(15,30))
            self.player.hp=min(self.player.max_hp,self.player.hp+total_dmg)
            self.ps.emit(self.player.x,self.player.y,20,NEON_RED,speed_range=(2,6),life_range=(20,50))
        # ---- 机甲风暴: spawn drones that shoot 3 bullets/sec each ----
        elif sk=='a_mech_storm':
            lv = self.player.active_skills.get(sk, 1)
            drone_count = 4 + (lv - 1) * 2  # Lv1:4, Lv2:6, Lv3:8
            self.drones = []
            for i in range(drone_count):
                angle = i * (2 * math.pi / drone_count)
                self.drones.append({
                    'angle': angle,
                    'hp': 3,
                    'max_hp': 3,
                    'radius': 60,
                    'shoot_cd': 0,
                    'timer': 600, 'max_timer': 600,  # 15 seconds
                    'x': 0, 'y': 0,
                })
        # ---- 影分身术: 6 clones that shoot in all directions ----
        elif sk=='a_shadow_clone':
            lv = self.player.active_skills.get(sk, 1)
            clone_count = [2, 4, 6][max(0, min(lv-1, 2))]
            self.player.clone_timer = 600  # 10 seconds
            self.player.clone_count = clone_count
        # ---- 电磁轨道炮: 贯穿光束 ----
        elif sk=='a_railgun':
            lv = self.player.active_skills.get(sk, 1)
            dmg = [20, 35, 50][min(lv-1,2)]
            for e in self.enemies[:]:
                if not e.alive: continue
                if abs(e.x - self.player.x) < 35 and e.y < self.player.y:
                    e.take_damage(dmg)
                    if lv >= 3 and not isinstance(e, Boss): e.stun_timer = max(getattr(e,'stun_timer',0), 60)
            self.ps.emit(self.player.x, self.player.y - 20, 18, (180,120,255))
            self.sound.play('laser')
            self.floating.append(FloatingText(self.player.x, self.player.y - 50, '电磁轨道炮', (180,120,255), 22, 60))
        # ---- 等离子炮台 ----
        elif sk=='a_plasma_turret':
            lv = self.player.active_skills.get(sk, 1)
            cnt = [1,2,3][min(lv-1,2)]
            for i in range(cnt):
                self.drones.append({
                    'angle': i * (2 * math.pi / max(1,cnt)),
                    'hp': 6, 'max_hp': 6,
                    'radius': 70, 'shoot_cd': 0,
                    'timer': 600, 'max_timer': 600,
                    'x': 0, 'y': 0,
                })
            self.sound.play('drone_s')
            self.floating.append(FloatingText(self.player.x, self.player.y - 50, '等离子炮台', (0,200,255), 22, 60))
        # ---- 毒液喷射 ----
        elif sk=='a_toxic_spit':
            lv = self.player.active_skills.get(sk, 1)
            dmg = [2,4,6][min(lv-1,2)]
            dur = [180,240,300][min(lv-1,2)]
            b = Bullet(self.player.x, self.player.y - 15, 0, -6, (0,220,80), 9, dmg, True)
            b.poison = {'dps': dmg, 'duration': dur}
            self.pb.append(b)
            if lv >= 3:
                for ang_deg in [-15,15]:
                    ang = math.radians(ang_deg)
                    b2 = Bullet(self.player.x, self.player.y - 15, math.sin(ang)*6, -math.cos(ang)*6, (0,220,80), 9, dmg, True)
                    b2.poison = {'dps': dmg, 'duration': dur}
                    self.pb.append(b2)
        # ---- 生化导弹 ----
        elif sk=='a_bio_missile':
            lv = self.player.active_skills.get(sk, 1)
            cnt = [2,3,4][min(lv-1,2)]
            for i in range(cnt):
                ang = math.radians(-30 + i * (60 / max(1, cnt-1)))
                b = Bullet(self.player.x, self.player.y - 10, math.sin(ang)*4, -math.cos(ang)*4, (200,255,0), 8, 6, True)
                b.homing = 3
                b.explosive = True
                self.pb.append(b)
            self.sound.play('fire')
            self.floating.append(FloatingText(self.player.x, self.player.y - 50, '生化导弹', (200,255,0), 22, 60))
        # ============ 第二章科技技能 ============
        elif sk=='a_quantum_shield':
            lv = self.player.active_skills.get(sk, 1)
            dur = [180,300,480][min(lv-1,2)]
            self.player.invincible = max(self.player.invincible, dur)
            self.player._quantum_reflect = True
            self.ps.emit(self.player.x,self.player.y,20,(100,200,255))
            self.sound.play('shield')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'量子护盾',(100,200,255),22,60))
        elif sk=='a_emp_pulse':
            lv = self.player.active_skills.get(sk, 1)
            dur = [120,180,300][min(lv-1,2)]
            for e in self.enemies:
                if e.alive: e.stun_timer = max(getattr(e,'stun_timer',0), dur)
            for b in self.eb: self.bullet_pool.release(b)
            self.eb.clear()
            self.ps.emit(WIDTH//2,HEIGHT//2,40,(0,255,200))
            self.sound.play('emp')
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-40,'EMP脉冲',(0,255,200),26,90))
        elif sk=='a_tactical_drones':
            lv = self.player.active_skills.get(sk, 1)
            cnt = [3,5,8][min(lv-1,2)]
            for i in range(cnt):
                self.drones.append({'angle':i*(2*math.pi/cnt),'hp':4,'max_hp':4,'radius':60,'shoot_cd':0,'timer':600,'max_timer':600,'x':0,'y':0})
            self.sound.play('drone_s')
            self.floating.append(FloatingText(self.player.x,self.player.y-50,'战术无人机群',(180,200,255),22,60))
        elif sk=='a_energy_overload':
            lv = self.player.active_skills.get(sk, 1)
            dur = [300,480,720][min(lv-1,2)]
            self.player._energy_overload_timer = dur
            self.player._energy_overload_mult = 3
            self.ps.emit(self.player.x,self.player.y,25,(255,200,0))
            self.sound.play('fire')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'能量过载',(255,200,0),22,60))
        elif sk=='a_time_fold':
            lv = self.player.active_skills.get(sk, 1)
            dur = [180,300,480][min(lv-1,2)]
            for b in self.eb:
                if b.alive: b.vx *= 0.5; b.vy *= 0.5
            self.player._time_fold_timer = dur
            self.ps.emit(WIDTH//2,HEIGHT//2,30,(100,100,255))
            self.sound.play('freeze_s')
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-40,'时空折叠',(100,100,255),26,90))
        elif sk=='a_magnetic_storm':
            lv = self.player.active_skills.get(sk, 1)
            radius = [80,120,160][min(lv-1,2)]
            for e in self.enemies:
                if e.alive and not isinstance(e, Boss):
                    dx=self.player.x-e.x; dy=self.player.y-e.y; d=math.hypot(dx,dy)
                    if d < radius and d > 0: e.x += dx/d*30; e.y += dy/d*30
            self.ps.emit(self.player.x,self.player.y,25,(200,100,255))
            self.sound.play('storm_s')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'磁暴牵引',(200,100,255),22,60))
        elif sk=='a_antimatter_bomb':
            lv = self.player.active_skills.get(sk, 1)
            dmg = [30,50,80][min(lv-1,2)]
            for e in self.enemies:
                if e.alive:
                    if isinstance(e, Boss): e.take_damage(dmg)
                    else: e.take_damage(dmg)
            for b in self.eb: self.bullet_pool.release(b)
            self.eb.clear()
            self.ps.emit(WIDTH//2,HEIGHT//2,50,(255,0,255))
            self.shockwaves.append(Shockwave(WIDTH//2,HEIGHT//2,300,(255,0,255),8,dmg))
            self.sound.play('bomb_s')
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'反物质弹',(255,0,255),28,90))
        elif sk=='a_holo_decoy':
            lv = self.player.active_skills.get(sk, 1)
            cnt = [1,2,3][min(lv-1,2)]
            for i in range(cnt):
                dx = random.randint(-80,80); dy = random.randint(-40,40)
                self.drones.append({'angle':0,'hp':8,'max_hp':8,'radius':0,'shoot_cd':999,'timer':600,'max_timer':600,'x':self.player.x+dx,'y':self.player.y+dy,'decoy':True})
            self.sound.play('drone_s')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'全息诱饵',(100,255,255),22,60))
        # ============ 第三章生物技能 ============
        elif sk=='a_spine_burst':
            lv = self.player.active_skills.get(sk, 1)
            dmg = [20,35,50][min(lv-1,2)]
            for ang_deg in range(0,360,20):
                ang = math.radians(ang_deg)
                b = Bullet(self.player.x,self.player.y,math.cos(ang)*6,math.sin(ang)*6,(180,0,0),7,dmg,True)
                self.pb.append(b)
            self.ps.emit(self.player.x,self.player.y,20,(180,0,0))
            self.sound.play('explosion')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'脊刺爆发',(180,0,0),22,60))
        elif sk=='a_parasite_spore':
            lv = self.player.active_skills.get(sk, 1)
            for i in range(6):
                ang = math.radians(i*60)
                b = Bullet(self.player.x,self.player.y,math.cos(ang)*5,math.sin(ang)*5,(0,200,0),6,3,True)
                b.poison = {'dps':2,'duration':180}
                self.pb.append(b)
            self.sound.play('poison')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'寄生孢子',(0,200,0),22,60))
        elif sk=='a_devour_evo':
            self.player._devour_evo = True
            self.sound.play('evo')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'吞噬进化激活',(255,100,0),22,60))
        elif sk=='a_corrode_zone':
            lv = self.player.active_skills.get(sk, 1)
            radius = [100,150,200][min(lv-1,2)]
            self.player._corrode_zone = {'x':self.player.x,'y':self.player.y-50,'radius':radius,'timer':300,'dps':lv}
            self.ps.emit(self.player.x,self.player.y-50,20,(0,180,0))
            self.sound.play('poison')
            self.floating.append(FloatingText(self.player.x,self.player.y-80,'腐蚀领域',(0,180,0),22,60))
        elif sk=='a_toxic_bomb':
            lv = self.player.active_skills.get(sk, 1)
            dmg = [10,15,20][min(lv-1,2)]
            radius = [80,120,160][min(lv-1,2)]
            for e in self.enemies:
                if e.alive and math.hypot(e.x-self.player.x,e.y-self.player.y) < radius:
                    e.take_damage(dmg)
                    e.poison_timer = max(getattr(e,'poison_timer',0), 180)
                    e.poison_dps = max(getattr(e,'poison_dps',0), lv)
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,radius,(0,200,0),6,dmg))
            self.ps.emit(self.player.x,self.player.y,25,(0,200,0))
            self.sound.play('poison')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'毒爆弹',(0,200,0),22,60))
        elif sk=='a_bio_armor':
            lv = self.player.active_skills.get(sk, 1)
            pct = [0.20,0.35,0.50][min(lv-1,2)]
            dur = 600
            self.player._bio_armor_timer = dur
            self.player._bio_armor_pct = pct
            self.ps.emit(self.player.x,self.player.y,15,(0,255,100))
            self.sound.play('shield')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'生物护甲',(0,255,100),22,60))
        elif sk=='a_hive_spawn':
            lv = self.player.active_skills.get(sk, 1)
            cnt = [2,4,6][min(lv-1,2)]
            for i in range(cnt):
                e = Enemy('swarm', self.player.x+random.randint(-40,40), self.player.y-30, self.wave)
                e.hp = 3; e.contact_dmg = 2; e.friendly_minion = True
                self.enemies.append(e)
            self.sound.play('summon')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'母巢孵化',(0,180,0),22,60))
        elif sk=='a_alien_split':
            lv = self.player.active_skills.get(sk, 1)
            cnt = [1,2,3][min(lv-1,2)]
            for i in range(cnt):
                dx = random.randint(-60,60)
                b = Bullet(self.player.x+dx,self.player.y,0,-5,(200,0,200),12,self.player.atk*2,True)
                b.explosive = True
                self.pb.append(b)
            self.sound.play('summon')
            self.floating.append(FloatingText(self.player.x,self.player.y-40,'异形分裂体',(200,0,200),22,60))
        # ============ 第二章通用大招 ============
                # ===== Ch1 Ultimates =====
        elif sk=='u_chain_storm':
            if not self._ch_lock(sk, 1): return
            for e in self.enemies:
                if e.alive: e.take_damage(15)
            for _ in range(20): self.ps.emit(random.randint(40,WIDTH-40),random.randint(60,HEIGHT-100),5,(180,255,255))
            self.sound.play('laser'); self.trigger_shake(8, 20); self.trigger_flash((180,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'????',(180,255,255),28,120))
        # ===== Ch2 Ultimates =====
        elif sk=='u_rift_overload':
            if not self._ch_lock(sk, 2): return
            for e in self.enemies:
                if e.alive and not isinstance(e, Boss):
                    e.mark_timer = max(getattr(e,'mark_timer',0), 480)
                    e.armor_break_timer = max(getattr(e,'armor_break_timer',0), 480)
                    e.stun_timer = max(getattr(e,'stun_timer',0), 60)
            self.ps.emit(WIDTH//2,HEIGHT//2,40,(100,200,255)); self.sound.play('emp')
            self.trigger_shake(8, 20); self.trigger_flash((100,200,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'????',(100,200,255),28,120))
        elif sk=='u_quantum_echo':
            if not self._ch_lock(sk, 2): return
            self.player.clone_timer = max(self.player.clone_timer, 600)
            self.player.clone_count = max(self.player.clone_count, 4)
            self.player.invincible = max(self.player.invincible, 180)
            self.ps.emit(self.player.x,self.player.y,30,(0,255,200)); self.sound.play('shield')
            self.trigger_shake(8, 20); self.trigger_flash((0,255,200), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'????',(0,255,200),28,120))
        elif sk=='u_phase_cannon':
            if not self._ch_lock(sk, 2): return
            for e in self.enemies:
                if e.alive:
                    e.take_damage(25)
                    e.disintegrate_timer = max(getattr(e,'disintegrate_timer',0), 300)
                    e.disintegrate_dps = max(getattr(e,'disintegrate_dps',0), 0.03)
            self.shockwaves.append(Shockwave(WIDTH//2,HEIGHT//2,300,(200,160,255),6,25))
            self.sound.play('laser'); self.trigger_shake(8, 20); self.trigger_flash((200,160,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'???',(200,160,255),28,120))
        elif sk=='u_gravity_crush':
            if not self._ch_lock(sk, 2): return
            cx, cy = WIDTH//2, HEIGHT//2
            for e in self.enemies:
                if e.alive and not isinstance(e, Boss) and math.hypot(e.x-cx,e.y-cy) < 280:
                    dx=cx-e.x; dy=cy-e.y; d=math.hypot(dx,dy)
                    if d > 0: e.x += dx/d*60; e.y += dy/d*60
                    e.take_damage(20)
            self.shockwaves.append(Shockwave(cx,cy,280,(100,150,255),4,20))
            self.ps.emit(cx,cy,40,(100,150,255)); self.sound.play('bomb_s')
            self.trigger_shake(8, 20); self.trigger_flash((100,150,255), 8)
            self.floating.append(FloatingText(cx,cy-60,'引力碾压',(100,150,255),28,120))
        elif sk=='u_plasma_wave':
            if not self._ch_lock(sk, 2): return
            for _ in range(30):
                if len(self.pb) >= Game.MAX_BULLETS: break
                lb = self.gb(self.player.x+random.randint(-60,60), self.player.y-40, random.uniform(-1,1)*3, -10, (0,200,255), 10, self.player.atk*2, True)
                lb.pierce = True; lb.pierce_count = 9999
                self.pb.append(lb)
            self.sound.play('laser'); self.trigger_shake(4, 10); self.trigger_flash((0,200,255), 6)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'等离子波',(0,200,255),28,120))
        elif sk=='u_quantum_split':
            if not self._ch_lock(sk, 2): return
            for b in list(self.pb):
                if b.alive and b.friendly:
                    for ang_deg in [-30, 30]:
                        if len(self.pb) >= Game.MAX_BULLETS: break
                        rad = math.radians(ang_deg)
                        nvx = b.vx*math.cos(rad)-b.vy*math.sin(rad)
                        nvy = b.vx*math.sin(rad)+b.vy*math.cos(rad)
                        nb = self.gb(b.x, b.y, nvx, nvy, (0,255,200), b.size, b.damage, True)
                        nb.pierce = b.pierce; nb.pierce_count = b.pierce_count
                        self.pb.append(nb)
            self.sound.play('upgrade'); self.trigger_flash((0,255,200), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'量子分裂',(0,255,200),28,120))
        elif sk=='u_time_accel':
            if not self._ch_lock(sk, 2): return
            self.player._time_accel_timer = 600
            self.sound.play('upgrade'); self.trigger_flash((255,200,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'时间加速',(255,200,0),28,120))
        elif sk=='u_emp_field':
            if not self._ch_lock(sk, 2): return
            for e in self.enemies:
                if e.alive: e.stun_timer = max(getattr(e,'stun_timer',0), 180); e.take_damage(10)
            for eb in list(self.eb): self.bullet_pool.release(eb)
            self.eb.clear()
            self.ps.emit(WIDTH//2,HEIGHT//2,50,(0,150,255)); self.sound.play('storm_s')
            self.trigger_shake(8, 20); self.trigger_flash((0,150,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'电磁领域',(0,150,255),28,120))
        elif sk=='u_drone_swarm':
            if not self._ch_lock(sk, 2): return
            self.player._drone_swarm_timer = 600
            self.sound.play('summon'); self.trigger_flash((0,200,200), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'无人机群',(0,200,200),28,120))
        elif sk=='u_laser_grid':
            if not self._ch_lock(sk, 2): return
            for x in range(0, WIDTH, 80):
                for e in self.enemies:
                    if e.alive and abs(e.x-x)<25: e.take_damage(20)
                self.ps.emit(x, HEIGHT//2, 5, (255,100,255))
            for y in range(0, HEIGHT, 80):
                for e in self.enemies:
                    if e.alive and abs(e.y-y)<25: e.take_damage(20)
                self.ps.emit(WIDTH//2, y, 5, (255,100,255))
            self.sound.play('laser'); self.trigger_shake(8, 20); self.trigger_flash((255,100,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'激光网格',(255,100,255),28,120))
        elif sk=='u_shock_pulse':
            if not self._ch_lock(sk, 2): return
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,250,(0,255,255),8,30))
            for e in self.enemies:
                if e.alive and math.hypot(e.x-self.player.x,e.y-self.player.y)<250:
                    e.take_damage(25); e.stun_timer = max(getattr(e,'stun_timer',0), 60)
            self.ps.emit(self.player.x,self.player.y,40,(0,255,255)); self.sound.play('bomb_s')
            self.trigger_shake(8, 20); self.trigger_flash((0,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'冲击脉冲',(0,255,255),28,120))
        elif sk=='u_phase_shift':
            if not self._ch_lock(sk, 2): return
            self.player._phase_shift_timer = 600
            self.sound.play('upgrade'); self.trigger_flash((180,180,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'相位偏移',(180,180,255),28,120))
        elif sk=='u_fusion_core':
            if not self._ch_lock(sk, 2): return
            self.shockwaves.append(Shockwave(WIDTH//2,HEIGHT//2,350,(255,180,0),6,60))
            for e in self.enemies:
                if e.alive: e.take_damage(50)
            self.ps.emit(WIDTH//2,HEIGHT//2,60,(255,180,0)); self.sound.play('bomb_s')
            self.trigger_shake(12, 30); self.trigger_flash((255,180,0), 10)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'聚变核心',(255,180,0),28,120))
        # ===== Ch3 Ultimates =====
        elif sk=='u_plague_nexus':
            if not self._ch_lock(sk, 3): return
            for e in self.enemies:
                if e.alive:
                    e.poison_timer = max(getattr(e,'poison_timer',0), 480)
                    e.poison_dps = max(getattr(e,'poison_dps',0), 4)
                    e.mark_timer = max(getattr(e,'mark_timer',0), 480)
            self.ps.emit(WIDTH//2,HEIGHT//2,50,(0,200,80)); self.sound.play('poison')
            self.trigger_shake(8, 20); self.trigger_flash((0,200,80), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'????',(0,200,80),28,120))
        elif sk=='u_hive_mind':
            if not self._ch_lock(sk, 3): return
            cnt = 0
            for e in self.enemies:
                if e.alive and not isinstance(e, Boss) and cnt < 5:
                    e.alive = False
                    ne = Enemy(e.etype, e.x, e.y, self.wave)
                    ne.hp = 3; ne.contact_dmg = 2; ne.color = NEON_GREEN
                    self.enemies.append(ne); cnt += 1
            self.ps.emit(WIDTH//2,HEIGHT//2,30,(0,255,0)); self.sound.play('summon')
            self.trigger_shake(8, 20); self.trigger_flash((0,255,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'????',(0,255,0),28,120))
        elif sk=='u_time_rot':
            if not self._ch_lock(sk, 3): return
            for e in self.enemies:
                if e.alive:
                    e.disintegrate_timer = max(getattr(e,'disintegrate_timer',0), 600)
                    e.disintegrate_dps = max(getattr(e,'disintegrate_dps',0), 0.05)
                    e.freeze_timer = max(getattr(e,'freeze_timer',0), 120)
            self.ps.emit(WIDTH//2,HEIGHT//2,45,(160,80,220)); self.sound.play('freeze_s')
            self.trigger_shake(8, 20); self.trigger_flash((160,80,220), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'????',(160,80,220),28,120))
        elif sk=='u_acid_rain':
            if not self._ch_lock(sk, 3): return
            self.player._acid_rain_timer = 480
            self.sound.play('poison'); self.trigger_flash((100,255,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'酸雨',(100,255,0),28,120))
        elif sk=='u_spore_burst':
            if not self._ch_lock(sk, 3): return
            for _ in range(40):
                if len(self.pb) >= Game.MAX_BULLETS: break
                ang = random.uniform(0, 360); rad = math.radians(ang)
                sb = self.gb(self.player.x, self.player.y, math.cos(rad)*8, math.sin(rad)*8, (150,255,0), 8, self.player.atk, True)
                sb.explosive = True
                self.pb.append(sb)
            self.ps.emit(self.player.x,self.player.y,30,(150,255,0)); self.sound.play('bomb_s')
            self.trigger_shake(8, 20); self.trigger_flash((150,255,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'孢子爆发',(150,255,0),28,120))
        elif sk=='u_tentacle_grasp':
            if not self._ch_lock(sk, 3): return
            for e in self.enemies:
                if e.alive and not isinstance(e, Boss) and math.hypot(e.x-self.player.x,e.y-self.player.y)<200:
                    dx=self.player.x-e.x; dy=self.player.y-e.y; d=math.hypot(dx,dy)
                    if d > 0: e.x += dx/d*80; e.y += dy/d*80
                    e.take_damage(15); e.freeze_timer = max(getattr(e,'freeze_timer',0), 120)
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,200,(180,80,255),4,15))
            self.sound.play('bomb_s'); self.trigger_flash((180,80,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'触手抓取',(180,80,255),28,120))
        elif sk=='u_bio_shield':
            if not self._ch_lock(sk, 3): return
            self.player._bio_shield_timer = 480
            self.player.hp = min(self.player.max_hp, self.player.hp + 20)
            self.ps.emit(self.player.x,self.player.y,20,(0,255,150)); self.sound.play('heal')
            self.trigger_flash((0,255,150), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'生物护盾',(0,255,150),28,120))
        elif sk=='u_venom_cloud':
            if not self._ch_lock(sk, 3): return
            self.player._venom_cloud_timer = 360
            self.sound.play('poison'); self.trigger_flash((0,200,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'毒雾',(0,200,0),28,120))
        elif sk=='u_parasite_bomb':
            if not self._ch_lock(sk, 3): return
            for e in self.enemies:
                if e.alive:
                    e.poison_timer = max(getattr(e,'poison_timer',0), 600)
                    e.poison_dps = max(getattr(e,'poison_dps',0), 6)
                    e.take_damage(10)
            self.ps.emit(WIDTH//2,HEIGHT//2,40,(0,180,0)); self.sound.play('bomb_s')
            self.trigger_shake(8, 20); self.trigger_flash((0,180,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'寄生炸弹',(0,180,0),28,120))
        elif sk=='u_mutagen_wave':
            if not self._ch_lock(sk, 3): return
            for e in self.enemies:
                if e.alive:
                    e.max_hp = max(1, e.max_hp // 2); e.hp = min(e.hp, e.max_hp)
                    e.take_damage(5)
            self.ps.emit(WIDTH//2,HEIGHT//2,40,(200,100,255)); self.sound.play('storm_s')
            self.trigger_shake(8, 20); self.trigger_flash((200,100,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'诱变波',(200,100,255),28,120))
        elif sk=='u_root_trap':
            if not self._ch_lock(sk, 3): return
            for e in self.enemies:
                if e.alive and not isinstance(e, Boss):
                    e.freeze_timer = max(getattr(e,'freeze_timer',0), 240)
                    e.take_damage(12)
            self.ps.emit(WIDTH//2,HEIGHT//2,30,(100,180,0)); self.sound.play('freeze_s')
            self.trigger_flash((100,180,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'根须陷阱',(100,180,0),28,120))
        elif sk=='u_flesh_golem':
            if not self._ch_lock(sk, 3): return
            self.player._flesh_golem_timer = 600
            self.sound.play('summon'); self.trigger_flash((200,50,50), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'血肉傀儡',(200,50,50),28,120))
        elif sk=='u_organism_nova':
            if not self._ch_lock(sk, 3): return
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,350,(0,255,100),6,60))
            for e in self.enemies:
                if e.alive: e.take_damage(50); e.poison_timer = max(getattr(e,'poison_timer',0), 300)
            self.ps.emit(self.player.x,self.player.y,60,(0,255,100)); self.sound.play('bomb_s')
            self.trigger_shake(12, 30); self.trigger_flash((0,255,100), 10)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'生体新星',(0,255,100),28,120))
        elif sk=='u_orbital_laser':
            self.player._laser_timer = 300  # 5 seconds at 60 FPS
            self.sound.play('laser')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'天基激光',(255,255,0),28,120))
        elif sk=='u_orbital_bomb':
            for i in range(20):
                x=random.randint(40,WIDTH-40); y=random.randint(60,HEIGHT-100)
                for e in self.enemies:
                    if e.alive and math.hypot(e.x-x,e.y-y)<60: e.take_damage(10)
                self.shockwaves.append(Shockwave(x,y,60,(255,100,0),6,10))
            self.sound.play('bomb_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'轨道轰炸',(255,100,0),28,120))
        elif sk=='u_cyber_storm':
            self.player._cyber_storm_timer = 300
            for e in self.enemies:
                if e.alive: e.take_damage(5); e.stun_timer = max(getattr(e,'stun_timer',0),60)
            self.ps.emit(WIDTH//2,HEIGHT//2,50,(0,200,255))
            self.sound.play('storm_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'赛博风暴',(0,200,255),28,120))
        elif sk=='u_quantum_annihil':
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,250,(200,0,255),6,50))
            for e in self.enemies:
                if e.alive and math.hypot(e.x-self.player.x,e.y-self.player.y)<250: e.take_damage(50)
            for b in self.eb: self.bullet_pool.release(b)
            self.eb.clear()
            self.sound.play('bomb_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'量子殦灭',(200,0,255),28,120))
        elif sk=='u_overclock_barrage':
            self.player._overclock_timer = 600
            self.player._overclock_mult = 5
            self.ps.emit(self.player.x,self.player.y,25,(255,200,0))
            self.sound.play('fire')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'超频弹幕',(255,200,0),28,120))
        elif sk=='u_plasma_array':
            for i in range(6):
                self.drones.append({'angle':i*(math.pi/3),'hp':10,'max_hp':10,'radius':80,'shoot_cd':0,'timer':600,'max_timer':600,'x':0,'y':0})
            self.sound.play('drone_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'等离子阵列',(0,180,255),28,120))
        elif sk=='u_time_freeze':
            for e in self.enemies:
                if e.alive: e.freeze_timer = max(getattr(e,'freeze_timer',0),300)
            self.ps.emit(WIDTH//2,HEIGHT//2,40,(100,100,255))
            self.sound.play('freeze_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'时空冻结',(100,100,255),28,120))
        elif sk=='u_emp_annihil':
            for e in self.enemies:
                if e.alive: e.stun_timer = max(getattr(e,'stun_timer',0),180); e.take_damage(20)
            for b in self.eb: self.bullet_pool.release(b)
            self.eb.clear()
            self.ps.emit(WIDTH//2,HEIGHT//2,50,(0,255,200))
            self.sound.play('emp')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'全域EMP',(0,255,200),28,120))
        elif sk=='u_shield_matrix':
            self.player.invincible = max(self.player.invincible, 600)
            self.player.hp = self.player.max_hp
            self.ps.emit(self.player.x,self.player.y,30,(255,255,100))
            self.sound.play('shield')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'护盾矩阵',(255,255,100),28,120))
        elif sk=='u_fusion_strike':
            self.shockwaves.append(Shockwave(WIDTH//2,HEIGHT//2,400,(255,200,0),4,100))
            for e in self.enemies:
                if e.alive: e.take_damage(100)
            for b in self.eb: self.bullet_pool.release(b)
            self.eb.clear()
            self.sound.play('bomb_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,200,0), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'核聚变打击',(255,200,0),32,120))
        # ============ 第三章通用大招 ============
        elif sk=='u_hive_summon':
            for i in range(12):
                e = Enemy('swarm', random.randint(40,WIDTH-40), self.player.y-50, self.wave)
                e.hp = 3; e.contact_dmg = 2
                self.enemies.append(e)
            self.sound.play('summon')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'异形母巢',(0,180,0),28,120))
        elif sk=='u_abyss_devour':
            total = 0
            for e in self.enemies:
                if e.alive: e.take_damage(15); total += 3
            self.player.hp = min(self.player.max_hp, self.player.hp + total)
            self.ps.emit(self.player.x,self.player.y,30,(180,0,0))
            self.sound.play('poison')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'深渊吞噬',(180,0,0),28,120))
        elif sk=='u_bloodvine_frenzy':
            for e in self.enemies:
                if e.alive:
                    e.poison_timer = max(getattr(e,'poison_timer',0), 480)
                    e.poison_dps = max(getattr(e,'poison_dps',0), 3)
                    e.stun_timer = max(getattr(e,'stun_timer',0), 120)
            self.ps.emit(WIDTH//2,HEIGHT//2,40,(0,180,0))
            self.sound.play('poison')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'血藤狂潮',(0,180,0),28,120))
        elif sk=='u_spore_storm':
            for e in self.enemies:
                if e.alive:
                    e.poison_timer = max(getattr(e,'poison_timer',0), 480)
                    e.poison_dps = max(getattr(e,'poison_dps',0), 2)
            self.ps.emit(WIDTH//2,HEIGHT//2,50,(0,200,0))
            self.sound.play('poison')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'孢子风暴',(0,200,0),28,120))
        elif sk=='u_corrode_rain':
            self.player._corrode_rain_timer = 600
            self.sound.play('poison')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'腐蚀之雨',(0,150,0),28,120))
        elif sk=='u_gene_surge':
            self.player._gene_surge_timer = 600
            self.player.atk *= 3; self.player.speed *= 2
            self.ps.emit(self.player.x,self.player.y,30,(255,0,100))
            self.sound.play('evo')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'基因暴走',(255,0,100),28,120))
        elif sk=='u_swarm_tide':
            for i in range(20):
                b = Bullet(random.randint(40,WIDTH-40), self.player.y-20, random.uniform(-2,2), -6, (200,200,0), 5, 3, True)
                b.homing = 5
                self.pb.append(b)
            self.sound.play('summon')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'虫潮涌动',(200,200,0),28,120))
        elif sk=='u_toxin_nova':
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,300,(0,255,0),5,30))
            for e in self.enemies:
                if e.alive and math.hypot(e.x-self.player.x,e.y-self.player.y)<300:
                    e.take_damage(30)
                    e.poison_timer = max(getattr(e,'poison_timer',0), 300)
                    e.poison_dps = max(getattr(e,'poison_dps',0), 3)
            self.sound.play('poison')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'毒核爆裂',(0,255,0),28,120))
        elif sk=='u_evo_fury':
            self.player._evo_fury_timer = 600
            self.player.atk *= 2; self.player.speed *= 2
            self.ps.emit(self.player.x,self.player.y,40,(255,50,50))
            self.sound.play('evo')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'进化狂怒',(255,50,50),28,120))
        elif sk=='u_doomsday_bio':
            self.shockwaves.append(Shockwave(self.player.x,self.player.y,500,(200,0,0),3,80))
            for e in self.enemies:
                if e.alive: e.take_damage(80)
            for i in range(8):
                e = Enemy('swarm', random.randint(40,WIDTH-40), self.player.y-50, self.wave)
                e.hp = 5; e.contact_dmg = 3
                self.enemies.append(e)
            self.sound.play('bomb_s')
            self.trigger_shake(8, 20)
            self.trigger_flash((255,255,255), 8)
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'终焉生物兵器',(200,0,0),32,120))

    def trigger_shake(self, intensity=5, duration=15):
        self.screen_shake_timer = max(self.screen_shake_timer, duration)
        self.screen_shake_intensity = max(self.screen_shake_intensity, intensity)
    def trigger_flash(self, color=(255,255,255), duration=6):
        self.screen_flash_color = color; self.screen_flash_timer = duration
    def trigger_slow_mo(self, duration=30):
        self.slow_mo_timer = max(self.slow_mo_timer, duration)

    def _get_mouse_pos(self, pos):
        if not self.fullscreen: return pos
        sw, sh = self.screen.get_size()
        scale = min(sw / WIDTH, sh / HEIGHT)
        scaled_w = int(WIDTH * scale)
        scaled_h = int(HEIGHT * scale)
        x_off = (sw - scaled_w) // 2
        y_off = (sh - scaled_h) // 2
        mx = int((pos[0] - x_off) / scale)
        my = int((pos[1] - y_off) / scale)
        return (mx, my)
    def draw(self):
        if self.fullscreen:
            _real_screen = self.screen
            self.screen = self.game_surface
        # Screen shake offset
        _si = max(0, self.screen_shake_intensity) if self.screen_shake_timer > 0 else 0
        shake_x = random.randint(-_si, _si) if _si > 0 else 0
        shake_y = random.randint(-_si, _si) if _si > 0 else 0
        self.screen.fill(DARK_BG);self.stars.draw(self.screen)
        if self.state==Game.SM: self._draw_menu()
        elif self.state==Game.SFS: self._draw_select()
        elif self.state==Game.SPA: self._draw_play()
        elif self.state==Game.SPS: self._draw_play();self._draw_pause()
        elif self.state==Game.SUP: self._draw_play();self._draw_upgrade()
        elif self.state==Game.SGO: self._draw_gameover()
        elif self.state==Game.SVI: self._draw_victory()
        if self.fullscreen:
            self.screen = _real_screen
            sw, sh = self.screen.get_size()
            scale = min(sw / WIDTH, sh / HEIGHT)
            scaled_w = int(WIDTH * scale)
            scaled_h = int(HEIGHT * scale)
            scaled = pygame.transform.scale(self.game_surface, (scaled_w, scaled_h))  # 使用scale替代smoothscale提升性能
            self.screen.fill((0, 0, 0))
            x_off = (sw - scaled_w) // 2
            y_off = (sh - scaled_h) // 2
            self.screen.blit(scaled, (x_off, y_off))
        pygame.display.flip()
    def _draw_menu(self):
        t=self.fl.render('像素之翼',True,NEON_CYAN)
        self.screen.blit(t,(WIDTH//2-t.get_width()//2,180))
        st=self.fs.render('Pixel Wings',True,NEON_BLUE)
        self.screen.blit(st,(WIDTH//2-st.get_width()//2,230))
        draw_pixel_art(self.screen,PLAYER_SHIP,WIDTH//2,300,3,{1:NEON_CYAN,2:NEON_BLUE,3:WHITE})
        if self.mt%60<45:
            h=self.fm.render('按 ENTER 选择战机',True,WHITE)
            self.screen.blit(h,(WIDTH//2-h.get_width()//2,380))
        # 操作说明（提升对比度）
        LIGHT_GRAY = (160,160,180)
        inf=self.ft.render('WASD/方向键 移动 | 空格 射击 | ESC 暂停',True,LIGHT_GRAY)
        self.screen.blit(inf,(WIDTH//2-inf.get_width()//2,470))
        fs_hint=self.ft.render('F11 全屏切换 | 鼠标点击 使用主动技能',True,LIGHT_GRAY)
        self.screen.blit(fs_hint,(WIDTH//2-fs_hint.get_width()//2,495))
        # 游戏目标
        goal=self.ft.render('目标: 保护基地，击败所有章节BOSS',True,NEON_YELLOW)
        self.screen.blit(goal,(WIDTH//2-goal.get_width()//2,540))
        tip=self.ft.render('提示: 每波结束后选择升级，合理搭配被动与主动技能',True,NEON_GREEN)
        self.screen.blit(tip,(WIDTH//2-tip.get_width()//2,565))
    def _draw_select(self):
        t=self.fl.render('选择你的战机',True,NEON_CYAN)
        self.screen.blit(t,(WIDTH//2-t.get_width()//2,30))
        st=self.fm.render('Choose Your Fighter',True,NEON_BLUE)
        self.screen.blit(st,(WIDTH//2-st.get_width()//2,70))
        # 预创建字体避免循环内重复创建
        font_small_14 = FloatingText._get_font(14)
        font_small_16 = FloatingText._get_font(16)
        for i,ft in enumerate(FIGHTERS):
            col=i%5;row=i//5
            cx=25+col*132;cy=90+row*310;sel=(i==self.fighter_sel)
            bg=(30,30,60) if sel else (20,20,35)
            pygame.draw.rect(self.screen,bg,(cx,cy,122,290),border_radius=8)
            border_color=NEON_CYAN if sel else GRAY
            pygame.draw.rect(self.screen,border_color,(cx,cy,122,290),3,border_radius=8)
            draw_pixel_art(self.screen,ft['ship'],cx+61,cy+45,3,ft['color_map'])
            nm=self.ft.render(ft['name'],True,WHITE)
            self.screen.blit(nm,(cx+61-nm.get_width()//2,cy+90))
            sub=font_small_14.render(ft['subtitle'],True,GRAY)
            self.screen.blit(sub,(cx+61-sub.get_width()//2,cy+108))
            dt=self.ft.render(ft['desc'],True,ft['color_map'].get(1,WHITE))
            self.screen.blit(dt,(cx+61-dt.get_width()//2,cy+128))
            d1=font_small_16.render(ft['detail'],True,NEON_YELLOW)
            self.screen.blit(d1,(cx+61-d1.get_width()//2,cy+148))
            d2=font_small_16.render(ft['detail2'],True,NEON_GREEN)
            self.screen.blit(d2,(cx+61-d2.get_width()//2,cy+165))
            hp_txt=self.ft.render('HP:{} SPD:{}'.format(ft['hp'],ft['speed']),True,GRAY)
            self.screen.blit(hp_txt,(cx+61-hp_txt.get_width()//2,cy+185))
            if sel:
                arrow_y=cy-12
                pygame.draw.polygon(self.screen,NEON_CYAN,[(cx+55,arrow_y),(cx+67,arrow_y),(cx+61,arrow_y+8)])
        if self.mt%60<45:
            h=self.ft.render('<-> 选择  ENTER/点击 确认  ESC 返回',True,GRAY)
            self.screen.blit(h,(WIDTH//2-h.get_width()//2,HEIGHT-30))
    def _draw_chapter_bg(self):
        chapter = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
        if chapter == 1:
            return  # 默认星空
        # 赛博科技风 / 生物进化风
        if not self._bg_chapter_cache.get(chapter):
            bg = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            if chapter == 2:
                bg.fill((0, 0, 0, 0))
                for x in range(0, WIDTH, 60):
                    h = random.randint(60, 200)
                    pygame.draw.rect(bg, (20, 40, 80, 140), (x, HEIGHT - h, 50, h))
                    pygame.draw.rect(bg, (0, 180, 255, 60), (x, HEIGHT - h, 50, h), 1)
                for y in range(0, HEIGHT, 40):
                    pygame.draw.line(bg, (0, 150, 255, 25), (0, y), (WIDTH, y))
            else:
                bg.fill((0, 0, 0, 0))
                for _ in range(40):
                    bx = random.randint(0, WIDTH); by = random.randint(0, HEIGHT)
                    r = random.randint(12, 36)
                    c = random.choice([(120, 0, 180, 40), (0, 180, 120, 40), (180, 0, 60, 30)])
                    pygame.draw.circle(bg, c, (bx, by), r)
            self._bg_chapter_cache[chapter] = bg
        _bg = self._bg_chapter_cache.get(chapter)
        if _bg: self.screen.blit(_bg, (0, 0))
        if chapter == 2 and self.mt % 90 < 3:
            flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            flash.fill((120, 180, 255, 30))
            self.screen.blit(flash, (0, 0))

    def _draw_play(self):
        self._draw_chapter_bg()
        if self.base_obj: self.base_obj.draw(self.screen)
        for e in self.enemies: e.draw(self.screen)
        for b in self.pb: b.draw(self.screen)
        for b in self.eb: b.draw(self.screen)
        for sw in self.shockwaves: sw.draw(self.screen)
        for h in self.weather_hazards: h.draw(self.screen)
        # Draw drones
        for dr in self.drones:
            sx, sy = int(dr['x']), int(dr['y'])
            pygame.draw.circle(self.screen, (180, 200, 255), (sx, sy), 10)
            pygame.draw.circle(self.screen, NEON_BLUE, (sx, sy), 10, 2)
            # HP bar
            bw = 16; bx = sx - bw // 2; by = sy - 16
            pygame.draw.rect(self.screen, DARK_GRAY, (bx, by, bw, 3))
            ratio = max(0, dr['hp'] / max(1, dr['max_hp']))
            pygame.draw.rect(self.screen, NEON_GREEN, (bx, by, int(bw * ratio), 3))
        if self.player: self.player.draw(self.screen)
        self.ps.draw(self.screen)
        for f in self.floating: f.draw(self.screen)
        self._draw_hud();self._draw_active_skills()
        if self.screen_flash_timer > 0 and self.screen_flash_color:
            flash_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            alpha = int(80 * (self.screen_flash_timer / 8))
            flash_surf.fill((*self.screen_flash_color[:3], min(255, alpha)))
            self.screen.blit(flash_surf, (0, 0))
        # 新手引导：前3波显示操作提示
        if self.wave <= 3 and self.player and self.player.alive:
            LIGHT_GRAY = (160,160,180)
            tips = {
                1: 'WASD移动 | 空格射击 | 保护下方基地!',
                2: '击杀敌人获得连击 | 连击越高分数越高',
                3: '每波结束后选择升级 | ESC可暂停',
            }
            tip_text = tips.get(self.wave, '')
            if tip_text and self.mt % 180 < 150:  # 3秒显示，0.5秒隐藏
                tt = self.ft.render(tip_text, True, LIGHT_GRAY)
                self.screen.blit(tt, (WIDTH//2 - tt.get_width()//2, HEIGHT - 90))
    def _draw_hud(self):
        if not self.player: return
        bw=150;bh=12;bx=10;by=10
        pygame.draw.rect(self.screen,DARK_GRAY,(bx,by,bw,bh))
        ratio=max(0,self.player.hp/max(1,self.player.max_hp))
        c=NEON_GREEN if ratio>0.5 else NEON_YELLOW if ratio>0.25 else NEON_RED
        pygame.draw.rect(self.screen,c,(bx,by,int(bw*ratio),bh))
        if self.player.temp_hp > 0:
            temp_ratio = min(1.0, self.player.temp_hp / max(1, self.player.max_hp))
            pygame.draw.rect(self.screen, NEON_BLUE, (bx + int(bw * ratio), by, int(bw * temp_ratio), bh))
        t=self.ft.render(f'HP {self.player.hp}/{self.player.max_hp}' + (f' +{self.player.temp_hp}' if self.player.temp_hp > 0 else ''),True,WHITE)
        self.screen.blit(t,(bx,by+bh+2))
        if getattr(self.player, "damage_reduce_pct", 0) > 0:
            dr=self.ft.render(f"减伤 {int(round(self.player.damage_reduce_pct*100))}%",True,NEON_GREEN)
            self.screen.blit(dr,(bx,by+bh+16))
        if getattr(self, '_fighter_evolution', None):
            evo_txt = 'Mk-II' if self._fighter_evolution == 'mk2' else '异化'
            ev=self.ft.render(f'进化: {evo_txt}',True,(255,200,0))
            self.screen.blit(ev,(bx+80,by+bh+16))
        wt=self.ft.render(f'波次: {min(self.wave,self.max_wave)}/{self.max_wave}',True,NEON_CYAN)
        self.screen.blit(wt,(WIDTH//2-wt.get_width()//2,10))
        if self.combo>1:
            ct=self.ft.render(f'连击 x{self.combo}',True,NEON_YELLOW)
            self.screen.blit(ct,(WIDTH-10-ct.get_width(),10))
            if self.combo >= 10 and self.mt % 30 < 15:
                combo_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                combo_surf.fill((255, 230, 0, 15))
                self.screen.blit(combo_surf, (0, 0))
        if not self.player.alive and not self.game_over:
            rtime=max(60,int(300*(0.65**self.player.revive_up)))  # 最低60帧=1秒
            sec=max(0,(rtime-self.revive_timer)//FPS+1)
            rt=self.fl.render(f'{sec}秒后复活',True,NEON_RED)
            self.screen.blit(rt,(WIDTH//2-rt.get_width()//2,HEIGHT//2))
        # Low HP warning pulse
        if self.player.alive and self.player.hp / max(1,self.player.max_hp) <= 0.25:
            pulse = int(abs(math.sin(self.mt * 0.08)) * 60)
            warn_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            warn_surf.fill((255, 0, 0, pulse))
            self.screen.blit(warn_surf, (0, 0))
        # Shield active glow
        if self.player.alive and getattr(self.player, 'invincible', 0) > 0:
            pulse2 = int(abs(math.sin(self.mt * 0.1)) * 30) + 10
            shield_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(shield_surf, (100, 200, 255, pulse2), (0, 0, WIDTH, HEIGHT), 4)
            self.screen.blit(shield_surf, (0, 0))
    def _draw_active_skills(self):
        if not self.player: return
        skills=[(k,v) for k,v in self.player.active_skills.items() if v>0 and k!='mutation']
        if not skills: return
        bw=50;gap=5;total=len(skills)*(bw+gap)-gap
        sx=WIDTH//2-total//2;sy=HEIGHT-65
        icons={'a_shield':'盾','a_bomb':'爆','a_slow':'缓',
               'a_beam':'激','a_dash':'闪','a_magnet':'引','a_drone':'僚',
               'a_heal':'愈','a_barrage':'弹',
               'a_freeze_zone':'冰','a_meteor':'陨','a_tornado':'风',
               'a_holy_baptism':'圣','a_shadow_drain':'吸','a_mech_storm':'机',
               'a_shadow_clone':'影',
               'a_railgun':'炮','a_plasma_turret':'台','a_toxic_spit':'毒','a_bio_missile':'导',
               'a_quantum_shield':'盾','a_emp_pulse':'电','a_tactical_drones':'机','a_energy_overload':'载',
               'a_time_fold':'时','a_magnetic_storm':'磁','a_antimatter_bomb':'反','a_holo_decoy':'诱',
               'a_spine_burst':'刺','a_parasite_spore':'孢','a_devour_evo':'吞','a_corrode_zone':'腐',
               'a_toxic_bomb':'爆','a_bio_armor':'甲','a_hive_spawn':'巢','a_alien_split':'裂',
               'u_orbital_laser':'激','u_orbital_bomb':'轰','u_cyber_storm':'赛','u_quantum_annihil':'殦',
               'u_overclock_barrage':'超','u_plasma_array':'阵','u_time_freeze':'冻','u_emp_annihil':'灭',
               'u_shield_matrix':'矩','u_fusion_strike':'核',
               'u_hive_summon':'巢','u_abyss_devour':'渊','u_bloodvine_frenzy':'藤','u_spore_storm':'孢',
               'u_corrode_rain':'雨','u_gene_surge':'基','u_swarm_tide':'虫','u_toxin_nova':'核',
               'u_evo_fury':'怒','u_doomsday_bio':'兵',
               'c1_armor_break':'破','c1_chain':'链','c1_mark':'标',
               'u_chain_storm':'雷',
               'c2_gravity_field':'引','c2_disintegrate':'解',
               'u_rift_overload':'隙','u_quantum_echo':'回','u_phase_cannon':'炮',
               'c3_link':'连',
               'u_plague_nexus':'瘟','u_hive_mind':'蜂','u_time_rot':'衰',
               'u_gravity_crush':'压','u_plasma_wave':'波','u_quantum_split':'裂','u_time_accel':'速',
               'u_emp_field':'磁','u_drone_swarm':'机','u_laser_grid':'网','u_shock_pulse':'冲',
               'u_phase_shift':'移','u_fusion_core':'聚',
               'u_acid_rain':'酸','u_spore_burst':'孢','u_tentacle_grasp':'触','u_bio_shield':'盾',
               'u_venom_cloud':'雾','u_parasite_bomb':'寄','u_mutagen_wave':'变','u_root_trap':'根',
               'u_flesh_golem':'傀','u_organism_nova':'星',
               'mutation':'变','mutation_1':'变','mutation_2':'变','mutation_3':'变'}
        # 使用缓存字体避免每帧创建
        font_18 = FloatingText._get_font(18)
        for i,(sk,lv) in enumerate(skills):
            bx=sx+i*(bw+gap);cd=self.player.active_cds.get(sk,0)
            bg=DARK_GRAY if cd>0 else NEON_BLUE
            pygame.draw.rect(self.screen,bg,(bx,sy,bw,bw),border_radius=5)
            pygame.draw.rect(self.screen,WHITE if cd>0 else NEON_CYAN,(bx,sy,bw,bw),2,border_radius=5)
            icon=icons.get(sk,'?')
            try:
                t=font_18.render(icon,True,WHITE)
                self.screen.blit(t,(bx+bw//2-t.get_width()//2,sy+8))
            except: pass
            if getattr(self, "_active_hold_dur", 0) > 0 and sk == getattr(self, "_active_hold_target", None):
                prog=min(1.0,self._active_hold_dur/180)
                pygame.draw.rect(self.screen,(255,80,80),(bx,sy,int(bw*prog),4))
            if cd>0:
                sec=max(1,cd//FPS)
                ct=self.ft.render(str(sec),True,NEON_YELLOW)
                self.screen.blit(ct,(bx+bw//2-ct.get_width()//2,sy+bw-16))
    def _draw_pause(self):
        self.screen.blit(self._overlay_150,(0,0))
        t=self.fl.render('暂停',True,WHITE);self.screen.blit(t,(WIDTH//2-t.get_width()//2,HEIGHT//2-60))
        h=self.fs.render('ESC 继续',True,GRAY);self.screen.blit(h,(WIDTH//2-h.get_width()//2,HEIGHT//2+10))
        q=self.ft.render('Q 返回菜单',True,GRAY);self.screen.blit(q,(WIDTH//2-q.get_width()//2,HEIGHT//2+50))
    def _draw_upgrade(self):
        self.screen.blit(self._overlay_180,(0,0))
        t=self.fl.render('选择加成',True,NEON_YELLOW);self.screen.blit(t,(WIDTH//2-t.get_width()//2,100))
        wt=self.fs.render(f'第{self.wave}波完成',True,NEON_CYAN)
        self.screen.blit(wt,(WIDTH//2-wt.get_width()//2,160))
        if not self.ucc: return
        for i,u in enumerate(self.ucc):
            bx=(WIDTH-len(self.ucc)*170+20)//2+i*170;by=300;sel=(i==self.ucs);bg=NEON_BLUE if sel else DARK_GRAY
            pygame.draw.rect(self.screen,bg,(bx,by,150,180),border_radius=10)
            pygame.draw.rect(self.screen,WHITE if sel else GRAY,(bx,by,150,180),3,border_radius=10)
            nt=self.fs.render(u.get('name',''),True,WHITE)
            self.screen.blit(nt,(bx+75-nt.get_width()//2,by+20))
            desc=u.get('desc','');lines=[desc[j:j+12] for j in range(0,len(desc),12)]
            for li,line in enumerate(lines):
                dt=self.ft.render(line,True,GRAY)
                self.screen.blit(dt,(bx+75-dt.get_width()//2,by+55+li*18))
            # 通过中文名反查uid以正确显示等级
            uid_key = None
            for k, v in UPGRADE_POOL.items():
                if v.get('name') == u.get('name', ''):
                    uid_key = k
                    break
            cnt=self.upgrade_counts.get(uid_key, 0) if uid_key else 0
            cat=u.get('category','basic')
            if cat=='refresh': lvtxt='免费刷新'
            elif cat=='passive': lvtxt=f'Lv{cnt}/3'
            elif cat=='active': lvtxt=f'Lv{cnt}/3' if cnt > 0 else '未获得'
            else: lvtxt=f'已升级{cnt}次 [无限]'
            ct=self.ft.render(lvtxt,True,NEON_YELLOW)
            self.screen.blit(ct,(bx+75-ct.get_width()//2,by+150))
        # 显示当前属性面板
        if self.player:
            p = self.player
            stats = [
                f'HP: {p.hp}/{p.max_hp}  攻击: {p.atk}  射速: Lv{p.atk_speed}',
                f'移速: {p.speed:.1f}  穿透: Lv{p.pierce}  追踪: Lv{p.homing}',
                f'基地HP: {self.base_obj.hp}/{self.base_obj.max_hp}' if self.base_obj else '',
            ]
            for si, sv in enumerate(stats):
                if sv:
                    st = self.ft.render(sv, True, NEON_CYAN)
                    self.screen.blit(st, (WIDTH//2 - st.get_width()//2, 500 + si * 20))
        if self.mt%60<45:
            ht=self.ft.render('<-> 选择  ENTER/点击 确认',True,GRAY)
            self.screen.blit(ht,(WIDTH//2-ht.get_width()//2,570))
    def _draw_gameover(self):
        self.screen.blit(self._overlay_150,(0,0))
        t=self.fl.render('游戏结束',True,NEON_RED);self.screen.blit(t,(WIDTH//2-t.get_width()//2,HEIGHT//2-80))
        ws=self.fs.render(f'进度: {min(self.wave,self.max_wave)}/{self.max_wave}',True,NEON_CYAN)
        self.screen.blit(ws,(WIDTH//2-ws.get_width()//2,HEIGHT//2+10))
        if self.max_combo>0:
            mc=self.fs.render(f'最高连击: {self.max_combo}',True,NEON_YELLOW)
            self.screen.blit(mc,(WIDTH//2-mc.get_width()//2,HEIGHT//2+40))
        h=self.fm.render('ENTER 返回菜单',True,GRAY);self.screen.blit(h,(WIDTH//2-h.get_width()//2,HEIGHT//2+90))
    def _draw_victory(self):
        t=self.fl.render('通关!',True,NEON_GREEN);self.screen.blit(t,(WIDTH//2-t.get_width()//2,HEIGHT//2-60))
        if self.mt%60<45:
            n=self.fm.render('ENTER 返回菜单',True,WHITE);self.screen.blit(n,(WIDTH//2-n.get_width()//2,HEIGHT//2+50))
    def run(self):
        try:
            while self.running:
                self.clock.tick(FPS);self.handle_events();self.update();self.draw()
        except Exception as e:
            import traceback
            log_path=os.path.join(os.path.dirname(os.path.abspath(__file__)),'crash.log')
            with open(log_path,'w',encoding='utf-8') as f:
                traceback.print_exc(file=f)
            print(f'Error: {e}');traceback.print_exc()
        finally: pygame.quit();sys.exit()
def main():
    try: g=Game();g.run()
    except Exception as e:
        print(f'Error: {e}');import traceback;traceback.print_exc();pygame.quit();sys.exit(1)
if __name__=='__main__': main()


