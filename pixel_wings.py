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
    51:("新纪元","第二阶段开始"),52:("铁壁防线","重型敌机编队"),53:("暗影突袭","快速敌机群"),
    54:("火力压制","寉集弹幕来袭"),55:("BOSS - 破坏者","强力攻击"),56:("雷暴战场","电磁干扰"),
    57:("深渊前哨","生物敌机出现"),58:("裂空袭击","瞬移敌机群"),59:("最终准备","迎接挑战"),
    60:("BOSS - 暗黑终统","全技能BOSS"),61:("星际战场","高级敌机出现"),62:("能量风暴","能量型敌机"),
    63:("时空裂缝","时间干扰战场"),64:("终极试炼","最强敌机编队"),65:("BOSS - 星际霸主","超强弹幕"),
    66:("深空战场","异星敌机"),67:("暗能涌动","能量型敌机群"),68:("绝对零度","冰冻战场"),
    69:("最后的光","接近终点"),70:("BOSS - 钢铁审判者","重火力压制"),
    71:("虚空袭击","异次元敌机"),72:("星辰大战","宇宙级战场"),73:("维度衰贮","绝望战场"),
    74:("终程序","最终试炼"),75:("BOSS - 星辰毁灭者","超级弹幕"),
    76:("黑洞边缘","强引力战场"),77:("宇宙风暴","全方位攻击"),78:("时空乱流","时间扭曲"),
    79:("最终防线","坚持到底"),80:("BOSS - 永恒守护者","无敌+反射"),
    81:("深渊陆地","生物异变"),82:("星核战场","核能敌机"),83:("虚无之境","异空间战场"),
    84:("终极进化","敌机进化"),85:("BOSS - 深渊主宰","吸血+召唤"),
    86:("绝望深渊","无尽战争"),87:("星辰终章","接近终点"),88:("最后的希望","最后准备"),
    89:("终极前线","最强敌机"),90:("BOSS - 深空领主","绝对力量"),
    91:("最终战役","开始"),92:("绝望战场","强敌如林"),93:("星辰尽头","最后的战场"),
    94:("终点前夜","最后准备"),95:("BOSS - 永恒之王","终极BOSS"),
    96:("绝对终章","最后的挑战"),97:("星辰终章","接近终点"),98:("最后的光","绝望之战"),
    99:("终极前夛","最终准备"),100:("BOSS - 终焉之王","终极之战"),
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
# ==================== ???? ====================
FIGHTER_VOID_SHIP = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,2,3,3,2,1,0],
    [1,2,3,0,0,3,2,1],
    [1,3,0,0,0,0,3,1],
    [0,1,2,3,3,2,1,0],
    [0,0,1,2,2,1,0,0],
    [0,1,0,1,1,0,1,0]]
FIGHTER_VOID_COLORS = [
    [0,0,0,1,1,0,0,0],
    [0,0,1,2,2,1,0,0],
    [0,1,2,3,3,2,1,0],
    [1,2,3,0,0,3,2,1],
    [1,3,0,0,0,0,3,1],
    [0,1,2,3,3,2,1,0],
    [0,0,1,2,2,1,0,0],
    [0,1,0,1,1,0,1,0]]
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
    # Hidden character: Void Walker (index 10)
    {
        'name': '虚空行者',
        'subtitle': 'Void Walker',
        'desc': '虚空之力型',
        'detail': '\u865a\u7a7a\u95ea\u907f \u865a\u7a7a\u4e4b\u773c',
        'detail2': '隐藏大招: 虚空风暴',
        'ship': FIGHTER_VOID_SHIP,
        'colors': FIGHTER_VOID_COLORS,
        'color_map': {1: (100,0,150), 2: (150,50,255), 3: (200,150,255)},
        'hp': 3, 'max_hp': 3, 'speed': 2.5, 'shoot_cd': 35,
        'active': {'a_void_storm': 3},
        'passive_upgrades': ['void_eye'],
        'bullet_color': (150,50,255),
        'void_eye': 1,
        'hidden': True,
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

class VoidVortex:
    def __init__(self,x,y,radius=200,strength=8,life=180,damage=1,color=(180,50,255),pb=None,atk=1,shockwaves=None,ShockwaveCls=None,gb=None,game=None):
        self.x=x;self.y=y;self.radius=radius;self.strength=strength;self.life=life;self.max_life=life;self.damage=damage;self.color=color;self.alive=True;self.t=0;self.pb=pb;self.atk=max(1,atk);self.shockwaves=shockwaves;self.ShockwaveCls=ShockwaveCls;self.exploded=False;self.explode_tick=-1;self.gb=gb;self.game=game
    def update(self,enemies,ps=None):
        self.t+=1;self.life-=1
        if self.life>0:
            for e in enemies:
                if not getattr(e,'alive',False): continue
                dx=self.x-e.x; dy=self.y-e.y
                d=math.hypot(dx,dy)
                if d<self.radius:
                    ratio=1.0-(d/self.radius)
                    pull=self.strength*(ratio**2)
                    if self.life<=18:
                        pull*=3.0
                    if d>1: e.x+=dx/d*pull; e.y+=dy/d*pull
                    if self.t%30==0:
                        e.stun_timer=max(getattr(e,'stun_timer',0),120)
                    if ps and self.t%3==0:
                        ps.emit(e.x, e.y, 2, self.color)
            if ps:
                arms=3
                for a in range(arms):
                    ang=self.t*0.35+a*(2*math.pi/arms)
                    r=max(8.0, self.radius*0.25 + self.radius*0.15*math.sin(self.t*0.2+a))
                    px=self.x+math.cos(ang)*r
                    py=self.y+math.sin(ang)*r
                    ps.emit(px, py, 2, self.color)
            if self.life<=18 and not self.exploded:
                self.start_explode(enemies,ps)
            return
        if not self.exploded:
            self.start_explode(enemies,ps)
        self.finish_explode(enemies,ps)
    def start_explode(self,enemies,ps=None):
        self.exploded=True
        self.explode_tick=self.t
        try:
            self._debug_text='Burst 90'
            self._pre_burst_pb = len(self.game.pb) if self.game and self.game.pb is not None else 0
        except Exception:
            pass
        if ps:
            for i in range(24):
                ang=i*(2*math.pi/24)
                px=self.x+math.cos(ang)*18
                py=self.y+math.sin(ang)*18
                ps.emit(px, py, 4, self.color)
        _pb = self.game.pb if self.game else self.pb
        _gb = self.game.gb if self.game else self.gb
        for i in range(90):
                ang=i*(2*math.pi/90)
                spd=4.0
                bvx=math.cos(ang)*spd
                bvy=math.sin(ang)*spd
                _bul = _gb(self.x,self.y,bvx,bvy,NEON_PURPLE,9,self.atk*2,True) if _gb is not None else Bullet(self.x,self.y,bvx,bvy,NEON_PURPLE,9,self.atk*2,True)
                _bul.life=240
                _bul._void_burst=True;_pb.append(_bul)
        try:
            self._debug_text=f"Burst {len(_pb)-getattr(self,chr(39)+chr(95)+chr(112)+chr(114)+chr(101)+chr(95)+chr(98)+chr(117)+chr(114)+chr(115)+chr(116)+chr(95)+chr(112)+chr(98)+chr(39),len(_pb))} / pb={len(_pb)}"
        except Exception:
            pass
        boom_r=10
        boom_dmg=max(1,self.damage*5)
        for e in enemies:
            if not getattr(e,'alive',False): continue
            if math.hypot(e.x-self.x,e.y-self.y)<boom_r:
                e.take_damage(boom_dmg)
                e.stun_timer=max(getattr(e,'stun_timer',0),600)
                if ps: ps.emit(e.x,e.y,6,self.color)
    def draw_debug(self, surface, font):
        label = getattr(self, '_debug_text', '')
        if not label:
            return
        try:
            t = font.render(label, True, (255,255,255))
            surface.blit(t, (int(self.x - t.get_width()//2), int(self.y - 60)))
        except Exception:
            pass
    def finish_explode(self,enemies,ps=None):
        age=self.t - self.explode_tick
        if ps:
            if age<18:
                n=10
                for i in range(n):
                    ang=i*(2*math.pi/n)+age*0.25
                    r=18+age*18
                    ps.emit(self.x+math.cos(ang)*r, self.y+math.sin(ang)*r, 2, self.color)
        if age>=20:
            self.alive=False

class VoidShockwave(Shockwave):
    def __init__(self, x, y, max_radius=80, color=(180,50,255), speed=4, damage=1, base_bullet_damage=1, ps=None):
        super().__init__(x, y, max_radius, color, speed, damage)
        self.base_bullet_damage = max(1, base_bullet_damage)
        self.ps = ps
    def hit_test(self, ex, ey, ew, eh):
        if not self.alive: return False
        d = math.hypot(self.x - ex, self.y - ey)
        return d <= self.radius + ew//2
    def damage_at(self, ex, ey):
        if not isinstance(self, VoidShockwave):
            return max(1, getattr(self, 'damage', 1))
        d = math.hypot(self.x - ex, self.y - ey)
        mult = max(0, 5 - int(d // 50))
        return max(0, self.base_bullet_damage * mult)
    def update(self):
        super().update()
        if self.ps and self.alive:
            n = 10
            for i in range(n):
                ang = i*(2*math.pi/n) + self.radius*0.08
                px = self.x + math.cos(ang)*self.radius
                py = self.y + math.sin(ang)*self.radius
                self.ps.emit(px, py, 2, self.color)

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
        elif self.kind=='blizzard':
            r=max(2,self.size)
            pygame.draw.circle(surface,(200,220,255,alpha),(cx,cy),r)
            pygame.draw.circle(surface,(240,245,255,alpha//2),(cx,cy),r+2)
        elif self.kind=='sandstorm':
            r=max(2,self.size)
            pygame.draw.circle(surface,(210,180,120,alpha),(cx,cy),r)
            pygame.draw.circle(surface,(180,150,90,alpha//2),(cx,cy),r+1)
        elif self.kind=='toxic':
            r=max(4,self.size)
            pygame.draw.circle(surface,(100,255,100,alpha//3),(cx,cy),r)
            pygame.draw.circle(surface,(150,255,150,alpha//4),(cx,cy),r+4)
        elif self.kind=='flood':
            r=max(4,self.size)
            pygame.draw.ellipse(surface,(80,160,255,alpha),(cx-r,cy-r//2,r*2,r))
            pygame.draw.ellipse(surface,(120,180,255,alpha//2),(cx-r-2,cy-r//2-2,r*2+4,r+4),2)
        elif self.kind=='quake':
            r=max(5,self.size)
            for ring in range(3):
                rr=r+ring*6
                a=max(0,alpha-ring*60)
                pygame.draw.circle(surface,(180,120,80,a),(cx,cy),rr,2)
            pygame.draw.circle(surface,(220,160,100,alpha),(cx,cy),max(2,r//2))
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
            progress = i / max(1, samples - 1)
            if wave_type == 'square':
                val = volume if math.sin(2 * math.pi * freq * t) >= 0 else -volume
            elif wave_type == 'sine':
                val = volume * math.sin(2 * math.pi * freq * t)
            elif wave_type == 'saw':
                val = volume * (2 * (t * freq % 1) - 1)
            elif wave_type == 'noise':
                val = volume * random.uniform(-1, 1)
            elif wave_type == 'chirp':
                # High-to-low frequency sweep with noise burst
                cur_freq = freq * (1.0 - progress * 0.7)
                sine_val = math.sin(2 * math.pi * cur_freq * t)
                noise_val = random.uniform(-1, 1) * 0.4
                val = volume * (sine_val * 0.7 + noise_val)
            elif wave_type == 'impact':
                # Punchy impact: fast sine sweep + noise crack
                cur_freq = freq * (1.0 + (1 - progress) * 2)
                sine_val = math.sin(2 * math.pi * cur_freq * t)
                noise_val = random.uniform(-1, 1) * 0.6
                val = volume * (sine_val * 0.5 + noise_val * 0.5)
            elif wave_type == 'ding':
                # Metallic clang: inharmonic overtones + noise burst attack
                decay_fast = math.exp(-progress * 18)
                decay_slow = math.exp(-progress * 4)
                attack = max(0, 1 - progress * 8)  # sharp attack
                f1 = math.sin(2 * math.pi * freq * t) * 0.6
                f2 = math.sin(2 * math.pi * freq * 1.6 * t) * 0.5
                f3 = math.sin(2 * math.pi * freq * 2.37 * t) * 0.4
                f4 = math.sin(2 * math.pi * freq * 3.15 * t) * 0.25
                f5 = math.sin(2 * math.pi * freq * 4.8 * t) * 0.15
                noise = random.uniform(-1, 1) * attack * 0.6
                ring = (f1 + f2 + f3 + f4 + f5) * decay_slow
                click = noise * decay_fast
                val = volume * (ring + click)
            elif wave_type == 'impact':
                # Punchy impact: fast sine sweep + noise crack
                cur_freq = freq * (1.0 + (1 - progress) * 2)
                sine_val = math.sin(2 * math.pi * cur_freq * t)
                noise_val = random.uniform(-1, 1) * 0.6
                val = volume * (sine_val * 0.5 + noise_val * 0.5)
            else:
                val = volume * math.sin(2 * math.pi * freq * t)
            if fade_out:
                val *= max(0, 1 - i / samples)
            data.append(int(max(-32767, min(32767, val * 32767))))
        return data
    def _generate_all(self):
        configs = [
            ('shoot',     {'freq': 800, 'duration': 0.08, 'volume': 0.2,  'wave_type': 'square'}),
            ('hit',       {'freq': 3000, 'duration': 0.15, 'volume': 0.25, 'wave_type': 'ding'}),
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
            # ===== Super Mutation Sound Effects =====
            ('super_acq',  {'freq': 80,  'duration': 1.2,  'volume': 0.5,  'wave_type': 'saw'}),   # Epic deep sweep
            ('super_fire',  {'freq': 1200, 'duration': 0.05, 'volume': 0.15, 'wave_type': 'square'}), # Rapid tick
            ('super_burst', {'freq': 600, 'duration': 0.18, 'volume': 0.3,  'wave_type': 'ding'}),   # Multi-shot burst
            ('super_crit',  {'freq': 2000, 'duration': 0.25, 'volume': 0.35, 'wave_type': 'impact'}), # Heavy crit impact
            ('super_boom',  {'freq': 50,  'duration': 0.9,  'volume': 0.45, 'wave_type': 'noise'}),  # Massive explosion
            ('super_shld',  {'freq': 900, 'duration': 0.3,  'volume': 0.3,  'wave_type': 'sine'}),   # Shield activation
            ('super_kill',  {'freq': 1500, 'duration': 0.35, 'volume': 0.4,  'wave_type': 'ding'}),   # Satisfying kill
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
        self.damage_reduce_pct = 0.0  # 百分比减伤
        self.mutation = 0  # 质变词条
        self.super_mut = 0  # 超质变类型: 0=无, 1=射速, 2=弹幕, 3=伤害, 4=爆炸, 5=防御
        self.bounce = 0
        self.big_shot = 0  # 子弹增大
        self.revive_up = 0
        self.player_hp_up = 0
        self.regen_speed = 1
        self.regen_amount = 1
        self.active_skills = {
            'a_shield': 0, 'a_bomb': 0, 'a_slow': 0,
            'a_beam': 0, 'a_barrage': 0, 'a_dash': 0, 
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
            'u_time_stop': 0, 'u_black_hole': 0, 'u_energy_absorb': 0, 'u_phantom_slash': 0, 'u_star_fall': 0, 'u_sword_aura': 0,
            'a_void_storm': 0, 'void_eye': 0,
        }
        self.active_cds = {k: 0 for k in self.active_skills}
        self.fighter_name = ''  # Will be set when selecting fighter
        self.clone_timer = 0; self.holy_baptism_timer = 0; self.holy_baptism_cd = 0; self.bullet_count = 0
        self.dash_timer = 0; self.dash_dir = 1; self.dash_dmg = 0; self.dash_cd_frame = 0
        self.clones = []
        self.drone_timer = 0
        self.drone_count = 0
        self.drone_shoot_cd = 0
        self.clone_count = 0
        self.thunder_proc_chance = 0  # 雷霆战机触发大招概率(%)(质变后从5%开始)
        self.mutation_proc_chance = 0  # 一级质变触发大招概率(%)(5%起步,每次射击+1%)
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
        _cc = self.clone_count
        if getattr(self, '_super_clone_boost', False):
            _cc = min(20, _cc * 2)
        if _cc > 0 and self.clone_timer > 0:
            new_clones = []
            half = _cc // 2
            spacing = 35
            for i in range(half):
                new_clones.append((self.x - (i + 1) * spacing, self.y))
            for i in range(half):
                new_clones.append((self.x + (i + 1) * spacing, self.y))
            self.clones = new_clones
        # Old drone system removed - now using Game.drones
    def take_damage(self, dmg=1):
        if self.invincible > 0: return False
        # 质变I重装: 50%反弹子弹
        if getattr(self, '_mut1_reflect', 0) > 0 and random.random() < self._mut1_reflect:
            self._mut1_reflect_bullet = True
        # 防御超之变: 50%概率免疫伤害, 未免疫则减伤75%
        if getattr(self, 'super_mut', 0) == 5:
            if random.random() < 0.5:
                self._super_immune_fx = True  # 标记免疫特效在碰撞中心渲染
                return False
            dmg = max(1, -(-dmg * 25 // 100))  # 75%减少, 向上取整
            self._super_reduce_fx = True  # 标记减伤特效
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
        self._spiral_omega = 0  # spiral angular velocity (rad/frame)
    def update(self, enemies=None):
        if self.homing > 0 and self.friendly and enemies:
            if self.target is None or not getattr(self.target, 'alive', False):
                closest = None; dist = 999999
                for e in enemies:
                    if getattr(e, 'alive', False):
                        d = math.hypot(e.x - self.x, e.y - self.y)
                        if d < dist: dist = d; closest = e
                self.target = closest
            # 每次都重新寻找离自己最近的敌人
            _new_closest = None; _new_dist = 999999
            for e in enemies:
                if getattr(e, 'alive', False):
                    d = math.hypot(e.x - self.x, e.y - self.y)
                    if d < _new_dist: _new_dist = d; _new_closest = e
            if _new_closest and _new_dist < 500:  # 500px追踪范围
                self.target = _new_closest
            if self.target and getattr(self.target, 'alive', False):
                dx = self.target.x - self.x; dy = self.target.y - self.y
                d = math.hypot(dx, dy)
                if d > 0:
                    strength = 0.04 + self.homing * 0.04  # 追踪力翻倍
                    self.vx += (dx / d) * strength; self.vy += (dy / d) * strength
                    spd = math.hypot(self.vx, self.vy)
                    max_spd = 8 + self.homing  # 最高速度提高
                    if spd > max_spd: self.vx = self.vx / spd * max_spd; self.vy = self.vy / spd * max_spd
        # Spiral bullets: rotate velocity vector each frame
        if self._spiral_omega:
            _cos = math.cos(self._spiral_omega); _sin = math.sin(self._spiral_omega)
            _nvx = self.vx * _cos - self.vy * _sin
            _nvy = self.vx * _sin + self.vy * _cos
            self.vx, self.vy = _nvx, _nvy
        # Trail particles for friendly bullets (every 3rd frame)
        if self.friendly and hasattr(self, '_trail_tick'):
            self._trail_tick += 1
        elif self.friendly:
            self._trail_tick = 0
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
        # 清理所有技能/质变相关动态属性，防止对象池复用时状态污染
        self._crit_chance = 0; self._stun_hit = 0; self._big_explode = 0; self._ninja_spin = False
        self._spiral_omega = 0
        self._super_explosion = False; self._super_instant_kill = False
        self._mut1_split = False; self._mut1_age = 0
        self._mut1_ice_trail = False; self._mut1_fire_zone = False
        self._mut1_heal_hit = 0; self._mut1_aoe_hit = 0
        self._frozen = False; self._orig_vx = 0; self._orig_vy = 0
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
        # ===== New unique enemy types =====
        'berserker':    {'hp': 4,  'speed': 1.5, 'shoot_cd': 120,   'color': (255, 50, 50),    'bullet_dmg': 2, 'contact_dmg': 3},
        'shield_gen':   {'hp': 6,  'speed': 0.3, 'shoot_cd': 300,   'color': (100, 200, 255),  'bullet_dmg': 1, 'contact_dmg': 1},
        'reflector':    {'hp': 4,  'speed': 0.6, 'shoot_cd': 180,   'color': (255, 255, 100),  'bullet_dmg': 1, 'contact_dmg': 2},
        'summoner':     {'hp': 8,  'speed': 0.4, 'shoot_cd': 600,   'color': (200, 100, 255),  'bullet_dmg': 1, 'contact_dmg': 2},
        'stunner':      {'hp': 3,  'speed': 1.0, 'shoot_cd': 150,   'color': (255, 200, 0),    'bullet_dmg': 1, 'contact_dmg': 2},
        'vampire':      {'hp': 5,  'speed': 0.8, 'shoot_cd': 200,   'color': (200, 0, 0),      'bullet_dmg': 2, 'contact_dmg': 2},
        'exploder':     {'hp': 3,  'speed': 1.8, 'shoot_cd': 9999,  'color': (255, 100, 0),    'bullet_dmg': 0, 'contact_dmg': 4},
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
        # ===== 4 new unique enemies =====
        'phantom':    {'hp': 4,  'speed': 0.9, 'shoot_cd': 180,  'color': (180, 180, 220), 'bullet_dmg': 1, 'contact_dmg': 2},
        'siphon':     {'hp': 5,  'speed': 0.5, 'shoot_cd': 240,  'color': (220, 0, 120),   'bullet_dmg': 1, 'contact_dmg': 2},
        'phase':      {'hp': 3,  'speed': 1.2, 'shoot_cd': 150,  'color': (0, 255, 255),   'bullet_dmg': 1, 'contact_dmg': 2},
        'juggernaut': {'hp': 15, 'speed': 0.25,'shoot_cd': 120,  'color': (100, 100, 120), 'bullet_dmg': 3, 'contact_dmg': 4},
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
        self._base_speed = self.speed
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
        # Siphon: drain player HP when nearby
        if et == 'siphon' and player is not None and player.alive:
            dist_to_player = math.hypot(player.x - self.x, player.y - self.y)
            if dist_to_player < 150 and self.move_timer % 30 == 0:
                player.hp = max(1, player.hp - 1)
                self.hp = min(self.max_hp, self.hp + 1)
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
        # ===== New enemy movement =====
        elif et == 'berserker':
            hp_pct = max(0.2, self.hp / max(1, self.max_hp))
            self.speed = self._base_speed * (2.5 - hp_pct)
            self.y += spd
        elif et == 'shield_gen':
            self.y += spd * 0.4
            if enemies and self.move_timer % 60 == 0:
                for e2 in enemies:
                    if e2 is not self and e2.alive and math.hypot(e2.x-self.x,e2.y-self.y) < 120:
                        if not hasattr(e2, '_shielded') or not e2._shielded:
                            e2._shielded = True; e2._shield_timer = 120
            if enemies:
                for e2 in enemies:
                    if hasattr(e2, '_shield_timer') and e2._shield_timer > 0:
                        e2._shield_timer -= 1
                        if e2._shield_timer <= 0: e2._shielded = False
        elif et == 'reflector':
            self.y += spd * 0.6
            self.x += math.sin(self.move_timer * 0.04) * 1.5
        elif et == 'summoner':
            self.y += spd * 0.3
            if self.move_timer % 300 == 0 and self.y > 30:
                ne = Enemy('grunt', self.x+random.randint(-20,20), self.y+20, self.wave)
                ne.hp = 1; ne.contact_dmg = 1
                if enemies is not None: enemies.append(ne)
        elif et == 'stunner':
            self.y += spd * 0.8
            self.x += math.sin(self.move_timer * 0.1) * 2
        elif et == 'vampire':
            self.y += spd * 0.7
        elif et == 'exploder':
            self.speed = min(4.0, self.speed + 0.02)
            if player is not None:
                dx = player.x - self.x; dy = player.y - self.y; d = max(1, math.hypot(dx, dy))
                self.x += dx / d * 1.5; self.y += dy / d * 1.5
            else:
                self.y += spd
        # Special ability enemy movement
        elif et == 'phantom':
            self.y += spd
            self._phantom_timer = getattr(self, '_phantom_timer', 0) + 1
            if self._phantom_timer >= 180: self._phantom_visible = not getattr(self, '_phantom_visible', True); self._phantom_timer = 0
            if not getattr(self, '_phantom_visible', True): self.invincible = max(getattr(self,'invincible',0), 2)
        elif et == 'siphon':
            self.y += spd * 0.6
            self.x += math.sin(self.move_timer * 0.03) * 1.5
        elif et == 'phase':
            self.y += spd * 0.8
            self._phase_timer = getattr(self, '_phase_timer', 0) + 1
            if self._phase_timer >= random.randint(60, 120):
                self.x = max(30, min(WIDTH-30, self.x + random.randint(-80, 80)))
                self._phase_timer = 0
        elif et == 'juggernaut':
            self.y += spd * 0.4
            # Immune to stun and freeze
            self.stun_timer = 0; self.freeze_timer = 0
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
    50: {'name': '终极霸主', 'hp': 10000, 'phases': 2, 'color': GOLD,        'speed': 2.5, 'size': 62},
    55: {'name': '破坏者', 'hp': 12000, 'phases': 2, 'color': NEON_RED, 'speed': 2.0, 'size': 60},
    60: {'name': '暗黑终统', 'hp': 15000, 'phases': 2, 'color': NEON_PURPLE, 'speed': 2.2, 'size': 62},
    65: {'name': '星际霸主', 'hp': 18000, 'phases': 2, 'color': NEON_CYAN, 'speed': 2.0, 'size': 64},
    70: {'name': '钢铁审判者', 'hp': 20000, 'phases': 2, 'color': NEON_RED, 'speed': 2.0, 'size': 64},
    75: {'name': '星辰毁灭者', 'hp': 25000, 'phases': 2, 'color': NEON_CYAN, 'speed': 2.0, 'size': 66},
    80: {'name': '永恒守护者', 'hp': 30000, 'phases': 2, 'color': GOLD, 'speed': 2.2, 'size': 68},
    85: {'name': '深渊主宰', 'hp': 40000, 'phases': 2, 'color': NEON_PURPLE, 'speed': 2.5, 'size': 70},
    90: {'name': '深空领主', 'hp': 50000, 'phases': 2, 'color': NEON_RED, 'speed': 2.2, 'size': 72},
    95: {'name': '永恒之王', 'hp': 80000, 'phases': 2, 'color': GOLD, 'speed': 2.5, 'size': 74},
    100: {'name': '终焉之王', 'hp': 300000, 'phases': 2, 'color': GOLD, 'speed': 2.5, 'size': 76},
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
        self.speed = 0; self.dash_timer = 0; self.dash_orig_speed = 0  # 防止 dash_timer 逻辑引用未定义属性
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
        # 基地减伤系统
        if getattr(self, 'damage_reduce_pct', 0) > 0:
            dmg = max(1, -(-int(dmg * (1 - self.damage_reduce_pct)) // 1))  # 向上取整
        # 防御超之变: 基地50%概率免疫伤害, 未免疫则减伤75%
        if getattr(self, '_super_mut_defense', False):
            if random.random() < 0.5:
                return False
            dmg = max(1, -(-dmg * 25 // 100))  # 75%减少, 向上取整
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
    'atk_speed': {'name': '攻击速度', 'desc': '每级射速-15%，最少0.1秒', 'max': 8, 'category': 'basic', 'cost': 25},
    'atk': {'name': '攻击力', 'desc': '每级攻击力+50%（最多+10） (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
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
    # magnet removed
    'a_drone': {'name': '僚机', 'desc': 'Lv1: 召唤跟随射击僚机8秒 (CD 20s)', 'max': 3, 'category': 'active', 'cost': 60},
    'a_heal': {'name': '治疗', 'desc': 'Lv1: 立即回复3HP (CD 12s)', 'max': 3, 'category': 'active', 'cost': 35},
    'a_freeze_zone': {'name': '冰冻领域', 'desc': 'Lv1:冻3s Lv2:冻5s Lv3:冻8s (CD 25s)', 'max': 3, 'category': 'active', 'cost': 70},
    'a_meteor': {'name': '陨石雨', 'desc': 'Lv1:20枚 Lv2:30枚 Lv3:40枚 各方向反弹 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 80},
'a_tornado': {'name': '龙卷风', 'desc': 'Lv1:每20px发射1颗(CD20s) Lv2:每15px(CD20s) Lv3:每15px(CD15s) 无限穿透+击退', 'max': 3, 'category': 'active', 'cost': 65},
'a_holy_baptism': {'name': '圣光洗礼', 'desc': 'Lv1:全屏1伤击退x3 | Lv2:x6 | Lv3:x9 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 85},
    'a_shadow_drain': {'name': '暗影吸血', 'desc': 'Lv1:伤害x3 Lv2:x5 Lv3:x8 吸血全体 (CD 15s)', 'max': 3, 'category': 'active', 'cost': 55},
    'a_mech_storm': {'name': '机甲风暴', 'desc': 'Lv1:4架僚机 Lv2:6架 Lv3:8架 每架每秒发射1枚瞄准最近敌人子弹 (CD 30s)', 'max': 3, 'category': 'active', 'cost': 75},
    'a_shadow_clone': {'name': '隐身分身术', 'desc': 'Lv1:2架 Lv2:4架 Lv3:6架 同步跟随战机 (CD 25s)', 'max': 3, 'category': 'active', 'cost': 75},
    'mutation_1': {'name': '质变I', 'desc': '独有属性+射击5%触发大招(+1%/次) (25%几率)', 'max': 1, 'category': 'mutation', 'cost': 80},
    'mutation_2': {'name': '质变II', 'desc': '射速x3 伤害x3 全角色固定 (5%几率出现)', 'max': 1, 'category': 'mutation', 'cost': 120},
    'mutation_3': {'name': '质变III', 'desc': '解锁超级特效 每个战机不同 (3%几率出现)', 'max': 1, 'category': 'mutation', 'cost': 150},
    'mutation_4': {'name': '质变IV', 'desc': '攻速x5 伤害x5 射速极限突破 大招强化 (1%几率出现)', 'max': 1, 'category': 'mutation', 'cost': 200},
    'super_mut_firerate': {'name': '射速超之变', 'desc': '射速强制改为一帧一发 (0.5%超质变)', 'max': 1, 'category': 'super_mutation', 'cost': 0},
    'super_mut_barrage': {'name': '弹幕超之变', 'desc': '射速x2 弹幕护卫满级 每次射10枚-45~45度密集子弹 (0.5%超质变)', 'max': 1, 'category': 'super_mutation', 'cost': 0},
    'super_mut_damage': {'name': '伤害超之变', 'desc': '伤害x5(至少10) 非BOSS10%秒杀 (0.5%超质变)', 'max': 1, 'category': 'super_mutation', 'cost': 0},
    'super_mut_explosion': {'name': '爆炸超之变', 'desc': '爆炸满级 伤害x2 爆炸扩散全屏 (0.5%超质变)', 'max': 1, 'category': 'super_mutation', 'cost': 0},
    'super_mut_defense': {'name': '防御超之变', 'desc': '血量x2.5 50%免疫 75%减伤 (0.5%超质变)', 'max': 1, 'category': 'super_mutation', 'cost': 0},
    'c1_armor_break': {'name': '\u7834\u7532\u51b2\u51fb', 'desc': 'Lv1:20%|Lv2:35%|Lv3:50% (\u7b2c\u4e00\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 40},
    'c1_chain': {'name': '\u94fe\u5f0f\u95ea\u7535', 'desc': 'Lv1:1\u8df3|Lv2:2\u8df3|Lv3:3\u8df3 (\u7b2c\u4e00\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 50},
    'c1_mark': {'name': '\u730e\u6740\u6807\u8bb0', 'desc': 'Lv1:30%|Lv2:50%|Lv3:80% (\u7b2c\u4e00\u7ae0)', 'max': 3, 'category': 'chapter_skill', 'cost': 45},
    'u_chain_storm': {'name': '\u94fe\u5f0f\u96f7\u66b4', 'desc': '\u5168\u5c4f\u94fe\u5f0f\u95ea\u7535 (CD 60s, \u7b2c\u4e00\u7ae0)', 'max': 1, 'category': 'chapter_skill', 'cost': 120},

    # ===== 新增特色大招 =====
    'u_time_stop': {'name': '时间静止', 'desc': 'Lv1:3s|Lv2:4s+伤害|Lv3:5s+重伤 CD45/35/25s', 'max': 3, 'category': 'chapter_skill', 'cost': 100},
    'u_black_hole': {'name': '黑洞吸引', 'desc': 'Lv1:5s|Lv2:6s+大范围|Lv3:7s+重伤 (合并:时空冻结) CD60/45/30s', 'max': 3, 'category': 'chapter_skill', 'cost': 120},
    'u_energy_absorb': {'name': '能量吸收', 'desc': 'Lv1:回20HP|Lv2:40HP+无敌3s|Lv3:60HP+无敌5s (合并:护盾矩阵) CD30/25/20s', 'max': 3, 'category': 'chapter_skill', 'cost': 80},
    'u_phantom_slash': {'name': '幻影斘击', 'desc': 'Lv1:x3|Lv2:x5+眩晕|Lv3:x8+重伤 CD45/35/25s', 'max': 3, 'category': 'chapter_skill', 'cost': 110},
    'u_star_fall': {'name': '星辰坠落', 'desc': 'Lv1:4s10颗|Lv2:6s15颗|Lv3:8s20颗+爆炸 (合并:剑气领域) CD50/40/30s', 'max': 3, 'category': 'chapter_skill', 'cost': 100},
    'u_sword_aura': {'name': '剑气领域', 'desc': 'Lv1:8s3刃|Lv2:10s4刃|Lv3:12s5刃+重伤 (合并:星辰坠落) CD40/35/30s', 'max': 3, 'category': 'chapter_skill', 'cost': 90},
    # Hidden character skills
    'void_eye': {'name': '\u865a\u7a7a\u4e4b\u773c', 'desc': '\u9501\u5b9a\u5148\u51fb\u4e2d\u7684\u654c\u4eba|\u8ffd\u8e2a+0.2|\u4f24\u5bbex2.5\u9010\u6b21\u53e0\u52a0|\u7729\u66555s', 'max': 3, 'category': 'passive', 'cost': 45},
    'a_void_storm': {'name': '\u865a\u7a7a\u98ce\u66b4', 'desc': 'Lv1:12颗|Lv2:18颗|Lv3:24颗环弹 CD30s', 'max': 3, 'category': 'active', 'cost': 100},

}
# ============================================================
# Skill Combo System: two Lv2+ skills merge into a super ultimate
# ============================================================
SKILL_COMBOS = {
    "combo_star_sword": ("u_star_fall", "u_sword_aura",
        "星陨剑域", "8秒陷石雨+旋转剑气 全屏AOE", (255, 220, 100)),
    "combo_ice_laser": ("a_freeze_zone", "a_beam",
        "冰冻光束", "冰冻激光横打 冻结+高伤5秒", (100, 200, 255)),
    "combo_meteor_bomb": ("a_bomb", "a_meteor",
        "陷石轰炸", "大范围陷石爆炸 清屏+火海", (255, 100, 0)),
    "combo_holy_tornado": ("a_tornado", "a_holy_baptism",
        "圣光旋风", "圣光龙卷风 无限穿透+回血+击退", (255, 255, 200)),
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
    SM='menu';SFS='select';SPA='playing';SPS='pause';SUP='upgrade';SGO='gameover';SVI='victory';SDM='duel_menu';SDS='duel_sel';SDC='duel_countdown';SDP='duel_play';SDD='duel_done'
    MAX_BULLETS = 600  # 子弹总数上限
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
        # Duel mode variables
        self.duel_mode=False;self.duel_ai=None;self.duel_rounds=0;self.duel_wins=0;self.duel_losses=0;self._ai_upgrades=[];self._player_upgrades=[]
        self.duel_sel=0;self.duel_ai_sel=0;self.duel_winner='';self.duel_upgrade_pending=False
        self.player=None
        self.enemies=[];self.pb=[];self.eb=[];self.shockwaves=[];self.vortices=[];self.floating=[]
        self.bullet_pool=BulletPool(200)
        self.wave=0;self.max_wave=100;self.wave_cd=0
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
        if ft.get('void_eye'): self.player.void_eye=ft['void_eye']
        self.player.fighter_type=self.fighter_sel
        self.player.fighter_color_map=ft['color_map']
        self.player.fighter_ship=ft['ship']
        self.player.fighter_bullet_color=ft['bullet_color']
        self.base_obj=Base(bonus=self.base_hp_bonus)
        for b in self.pb: self.bullet_pool.release(b)
        for b in self.eb: self.bullet_pool.release(b)
        self.enemies=[];self.pb=[];self.eb=[];self.shockwaves=[];self.vortices=[];self.floating=[]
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
        # Wave start visual
        if not is_boss:
            self.ps.emit(WIDTH//2, 30, 20, [(100,200,255),(150,230,255),(200,240,255)], speed_range=(1,4), life_range=(15,30), size=3)
        
        if is_boss:
            boss = Boss(wave_num)
            self.enemies.append(boss)
            self.sound.play('boss')
            self.sound.play('super_acq')
            self.trigger_flash((255,100,0), 20); self.trigger_shake(10, 30)
            # Boss entrance shockwaves
            for r in range(30, 400, 25):
                self.shockwaves.append(Shockwave(WIDTH//2, 60, r, (255, 100, 0), 5, 0))
            self.ps.emit(WIDTH//2, 60, 40, [(255,100,0),(255,50,0),(255,200,0),(200,0,0)], speed_range=(2,8), life_range=(20,50), size=4)
            self.floating.append(FloatingText(WIDTH//2, 100, "WARNING!", (255, 0, 0), 40, 90))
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
                if wave_num >= 8: available.append('berserker')
                if wave_num >= 12: available.extend(['stunner', 'exploder'])
                if wave_num >= 18: available.extend(['vampire', 'reflector'])
                if wave_num >= 25: available.extend(['shield_gen', 'summoner'])
                if wave_num >= 30: available.extend(['phantom', 'phase'])
                if wave_num >= 38: available.append('siphon')
                if wave_num >= 45: available.append('juggernaut')
                if wave_num >= 45: available.extend(['shield_adv', 'healer_adv', 'mirror_adv', 'parasite_adv', 'swarm_adv', 'turret_adv', 'ghost_adv', 'gravity_adv'])
                if wave_num >= 51: available.extend(['carrier', 'hacker'])
                if wave_num >= 61: available.extend(['leech', 'spitter', 'iron', 'charger', 'barrager'])
                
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
        chapter = 1
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 - 10, wn[0], NEON_CYAN, 22))
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 + 24, f'第{chapter}章', NEON_YELLOW, 18))
        # Fighter evolution on chapter change
        pass  # Fighter evolution removed (single chapter)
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
                    if ev.key==pygame.K_RETURN: self.state=Game.SDM;self.menu_sel=0
                    elif ev.key==pygame.K_d: self.state=Game.SDS;self.duel_sel=0;self.duel_ai_sel=random.randint(0,9);self.duel_mode=True
                elif self.state==Game.SDM:
                    if ev.key==pygame.K_UP: self.menu_sel=max(0,self.menu_sel-1)
                    elif ev.key==pygame.K_DOWN: self.menu_sel=min(1,self.menu_sel+1)
                    elif ev.key==pygame.K_RETURN:
                        if self.menu_sel==0: self.state=Game.SFS;self.fighter_sel=0;self.duel_mode=False
                        elif self.menu_sel==1: self.state=Game.SDS;self.duel_sel=0;self.duel_ai_sel=random.randint(0,9);self.duel_mode=True
                    elif ev.key==pygame.K_ESCAPE: self.state=Game.SM
                elif self.state==Game.SDS:
                    if ev.key==pygame.K_LEFT: self.duel_sel=max(0,self.duel_sel-1)
                    elif ev.key==pygame.K_RIGHT: self.duel_sel=min(9,self.duel_sel+1)
                    elif ev.key==pygame.K_UP and self.duel_sel >= 5: self.duel_sel -= 5
                    elif ev.key==pygame.K_DOWN and self.duel_sel < 5: self.duel_sel = min(9, self.duel_sel + 5)
                    elif ev.key==pygame.K_r: self.duel_ai_sel=random.randint(0,9)
                    elif ev.key==pygame.K_RETURN: self._start_duel()
                    elif ev.key==pygame.K_ESCAPE: self.state=Game.SDM
                elif self.state==Game.SDC:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SM;self.duel_mode=False
                elif self.state==Game.SDD:
                    if ev.key==pygame.K_RETURN: self._duel_next_round()
                    elif ev.key==pygame.K_ESCAPE: self.state=Game.SM;self.duel_mode=False
                elif self.state==Game.SFS:
                    if ev.key==pygame.K_LEFT: self.fighter_sel=max(0,self.fighter_sel-1)
                    elif ev.key==pygame.K_RIGHT: self.fighter_sel=min(9,self.fighter_sel+1)
                    elif ev.key==pygame.K_RETURN: self.start_game()
                    elif ev.key==pygame.K_SPACE: self.fighter_sel=10; self.start_game()  # Hidden character shortcut
                    elif ev.key==pygame.K_ESCAPE: self.state=Game.SM
                elif self.state==Game.SPA:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SPS
                    elif ev.key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4):
                        if self.player and self.player.alive:
                            _target = {pygame.K_1:1, pygame.K_2:2, pygame.K_3:3, pygame.K_4:4}[ev.key]
                            if _target > self.player.mutation:
                                self.player.mutation = _target
                                self.floating.append(FloatingText(self.player.x, self.player.y - 40, f'质变Lv{_target}', (255, 100, 255), 22, 60))
                                self.ps.emit(self.player.x, self.player.y, 30, [(255,100,255),(200,0,255),WHITE])
                                self.sound.play('upgrade')
                elif self.state==Game.SPS:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SPA
                    elif ev.key==pygame.K_q:
                        for _b in self.pb: self.bullet_pool.release(_b)
                        for _b in self.eb: self.bullet_pool.release(_b)
                        self.state=Game.SM;self.player=None;self.base_obj=None;self.enemies=[];self.pb=[];self.eb=[];self.drones=[];self.floating=[];self.shockwaves=[]
                elif self.state==Game.SUP:
                    if ev.key==pygame.K_LEFT: self.ucs=max(0,self.ucs-1)
                    elif ev.key==pygame.K_RIGHT: self.ucs=min(len(self.ucc)-1,self.ucs+1)
                    elif ev.key==pygame.K_RETURN: self._apply_upgrade()
                    elif ev.key==pygame.K_F5:
                        self._gen_upgrades()
                        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2-60, '作弊刷新!', (255,255,0), 28, 60))
                        self.sound.play('upgrade')
                elif self.state in (Game.SGO,Game.SVI):
                    if ev.key==pygame.K_RETURN: self.state=Game.SM
            if ev.type==pygame.MOUSEBUTTONDOWN and ev.button==1:
                ev.pos = self._get_mouse_pos(ev.pos)
                if self.state==Game.SPA: self._click_active(ev.pos)
                elif self.state==Game.SDC: pass  # no clicks during countdown
                elif self.state==Game.SDD: self._duel_next_round()
                elif self.state==Game.SDP: self._click_active(ev.pos)
                elif self.state==Game.SFS:
                    mx,my=ev.pos
                    for i in range(10):  # 10 visible, hidden not clickable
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
        for vx in self.vortices: vx.update(self.enemies, self.ps)
        self.vortices=[vx for vx in self.vortices if vx.alive]
        if len(self.vortices) > 200: self.vortices = self.vortices[-200:]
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
        if self.state==Game.SPA and self.wave>=1 and self.weather_kind:
            try: self.sound.play_weather_sound(self.weather_kind)
            except: pass
        elif hasattr(self, 'weather_kind') and not self.weather_kind:
            try: self.sound.stop_weather_sound()
            except: pass
        if self.state==Game.SPA and self.wave>=1:
            chapter = 1 if self.wave<=50 else (2 if self.wave<=100 else 3)
            if self.weather_cd>0: self.weather_cd-=1
            if self.weather_cd<=0:
                _w_chance = {1: 0.05, 2: 0.20, 3: 0.40}.get(chapter, 0.05)
                if random.random()<_w_chance:
                    _pool = ['meteor_shower','acid_rain','sandstorm','toxic_fog','lightning','blizzard','flood','solar_wind','thunderstorm','earthquake']
                    kind = random.choice(_pool)
                    self.weather_kind=kind; self.weather_timer=random.randint(360,600)
                    wn = {'meteor_shower':'陨石雨来袭!','acid_rain':'酸雨降临!','lightning':'雷暴来袭!','solar_wind':'太阳风暴发!','blizzard':'暴风雪来袭!','thunderstorm':'雷暴雨来袭!','sandstorm':'沙尘暴来袭!','toxic_fog':'毒雾笼罩!','flood':'洪水来袭!','earthquake':'地震!'}
                    wc = {'meteor_shower':(255,180,60),'acid_rain':(100,255,100),'lightning':(255,255,100),'solar_wind':(255,200,255),'blizzard':(200,220,255),'thunderstorm':(255,255,150),'sandstorm':(210,180,120),'toxic_fog':(150,255,150),'flood':(80,160,255),'earthquake':(180,120,80)}
                    self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-80, wn.get(kind,'天气变化!'), wc.get(kind,(255,255,255)), 26, 90))
                    self.screen_flash_color = wc.get(kind, (255,255,255))
                    self.screen_flash_timer = 15
                else:
                    _cd_lo = {1:360, 2:240, 3:150}.get(chapter, 360); _cd_hi = {1:720, 2:480, 3:360}.get(chapter, 720); self.weather_cd = random.randint(_cd_lo, _cd_hi)
            if self.weather_kind and self.weather_timer>0:
                self.weather_timer-=1
                if self.weather_kind == 'meteor_shower':
                    if self.mt%random.randint(30,120)==0:
                        side=random.choice(['top','left','right'])
                        if side=='top': x=random.randint(40,WIDTH-40); y=-30; vx=random.uniform(-2,2); vy=random.uniform(4,7)
                        elif side=='left': x=-30; y=random.randint(40,HEIGHT//2); vx=random.uniform(4,7); vy=random.uniform(1,3)
                        else: x=WIDTH+30; y=random.randint(40,HEIGHT//2); vx=random.uniform(-7,-4); vy=random.uniform(1,3)
                        self.weather_hazards.append(WeatherHazard('meteor',x,y,vx,vy,damage=5,life=200,size=8,color=(255,180,60)))
                elif self.weather_kind == 'acid_rain':
                    if self.mt%random.randint(6,30)==0:
                        x=random.randint(0,WIDTH); y=-10
                        self.weather_hazards.append(WeatherHazard('acid',x,y,random.uniform(-0.3,0.3),random.uniform(5,8),damage=1,life=150,size=3,color=(100,255,80)))
                elif self.weather_kind == 'lightning':
                    if self.mt%random.randint(60,120)==0:
                        x=random.randint(50,WIDTH-50)
                        self.weather_hazards.append(WeatherHazard('lightning',x,-20,0,12,damage=15,life=60,size=6,color=(255,255,100)))
                        self.screen_flash_color=(255,255,200); self.screen_flash_timer=5; self.sound.play('emp')
                elif self.weather_kind == 'solar_wind':
                    if self.mt%random.randint(20,60)==0:
                        y=random.randint(30,HEIGHT//2)
                        self.weather_hazards.append(WeatherHazard('solar',-30,y,random.uniform(6,10),random.uniform(-0.3,0.3),damage=3,life=180,size=5,color=(255,200,255)))
                elif self.weather_kind == 'blizzard':
                    if self.mt%random.randint(3,15)==0:
                        x=WIDTH+10; y=random.randint(0,HEIGHT)
                        self.weather_hazards.append(WeatherHazard('blizzard',x,y,random.uniform(-8,-4),random.uniform(-0.5,0.5),damage=2,life=120,size=4,color=(200,220,255)))
                elif self.weather_kind == 'thunderstorm':
                    if self.mt%random.randint(5,20)==0:
                        x=random.randint(0,WIDTH); y=-10
                        self.weather_hazards.append(WeatherHazard('acid',x,y,random.uniform(-0.2,0.2),random.uniform(6,9),damage=3,life=140,size=3,color=(200,200,255)))
                    if self.mt%random.randint(90,180)==0:
                        x=random.randint(50,WIDTH-50)
                        self.weather_hazards.append(WeatherHazard('lightning',x,-20,0,14,damage=15,life=50,size=6,color=(255,255,150)))
                        self.screen_flash_color=(255,255,200); self.screen_flash_timer=4; self.sound.play('emp')
                elif self.weather_kind == 'sandstorm':
                    if self.mt%random.randint(2,8)==0:
                        y=random.randint(30,HEIGHT-30)
                        self.weather_hazards.append(WeatherHazard('sandstorm',WIDTH+10,y,random.uniform(-9,-5),random.uniform(-1,1),damage=1,life=100,size=3,color=(210,180,120)))
                elif self.weather_kind == 'toxic_fog':
                    if self.mt%random.randint(10,40)==0:
                        x=random.randint(30,WIDTH-30); y=random.randint(80,HEIGHT-60)
                        self.weather_hazards.append(WeatherHazard('toxic',x,y,random.uniform(-0.5,0.5),random.uniform(-0.5,0.5),damage=1,life=180,size=12,color=(150,255,150)))
                elif self.weather_kind == 'flood':
                    if self.mt%random.randint(8,25)==0:
                        x=random.randint(30,WIDTH-30)
                        self.weather_hazards.append(WeatherHazard('flood',x,HEIGHT+10,random.uniform(-0.5,0.5),random.uniform(-6,-3),damage=2,life=160,size=8,color=(80,160,255)))
                elif self.weather_kind == 'earthquake':
                    if self.mt%random.randint(40,100)==0:
                        x=random.randint(30,WIDTH-30); y=random.randint(HEIGHT//2,HEIGHT-30)
                        self.weather_hazards.append(WeatherHazard('quake',x,y,0,random.uniform(-3,-1),damage=4,life=90,size=10,color=(180,120,80)))
                        self.trigger_shake(3,8)
            else:
                self.weather_kind=None
            for h in self.weather_hazards:
                h.update()
                if self.player and self.player.alive and abs(h.x-self.player.x)<(h.size+12) and abs(h.y-self.player.y)<(h.size+12):
                    self.player.take_damage(h.damage); self.ps.emit(h.x,h.y,6,NEON_RED); h.alive=False
                for e in self.enemies:
                    if not e.alive: continue
                    _hw=getattr(e,"w",20)//2; _hh=getattr(e,"h",20)//2
                    if abs(h.x-e.x)<(h.size+_hw) and abs(h.y-e.y)<(h.size+_hh):
                        e.take_damage(h.damage); self.ps.emit(e.x,e.y,6,NEON_ORANGE); h.alive=False; break
            self.weather_hazards=[h for h in self.weather_hazards if h.alive]
            # Laser sustained fire: 3 bullets per frame at -3/0/+3 degrees, 5 seconds
            if getattr(self.player, '_laser_timer', 0) > 0:
                self.player._laser_timer -= 1
                bx = self.player.x; by = self.player.y - self.player.h // 2
                for ang_deg in [-3, 0, 3]:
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
            # Time stop: freeze all enemies and bullets
            if getattr(self.player, '_time_stop_timer', 0) > 0:
                self.player._time_stop_timer -= 1
                for e in self.enemies:
                    if e.alive: e.freeze_timer = max(getattr(e,'freeze_timer',0), 10)
                for eb in self.eb:
                    if not hasattr(eb, '_frozen') or not eb._frozen:
                        eb._frozen = True; eb._orig_vx = eb.vx; eb._orig_vy = eb.vy
                        eb.vx = 0; eb.vy = 0
                if self.player._time_stop_timer <= 0:
                    for eb in self.eb:
                        if hasattr(eb, '_frozen') and eb._frozen:
                            eb.vx = eb._orig_vx; eb.vy = eb._orig_vy; eb._frozen = False
            # Black hole: pull enemies toward center
            if getattr(self.player, '_black_hole_timer', 0) > 0:
                self.player._black_hole_timer -= 1
                bx, by = self.player._black_hole_x, self.player._black_hole_y
                bh_radius = getattr(self.player, '_black_hole_radius', 300)
                bh_lv = getattr(self.player, '_black_hole_lv', 1)
                bh_dmg = {1:5, 2:10, 3:20}.get(bh_lv, 5)
                pull_str = {1:3, 2:5, 3:8}.get(bh_lv, 3)
                for e in self.enemies:
                    if e.alive and not isinstance(e, Boss):
                        dx = bx - e.x; dy = by - e.y
                        d = max(1, math.hypot(dx, dy))
                        if d < bh_radius:
                            # Closer = stronger pull (slow at edge, fast near center)
                            proximity = max(0, 1.0 - d / bh_radius)
                            pull_speed = pull_str * (1.0 + proximity * 6.0)
                            e.x += dx / d * pull_speed; e.y += dy / d * pull_speed
                            if d < 60:
                                # 1 damage per 0.1s (6 frames), doubling each tick, max 1000
                                if not hasattr(self, '_bh_dmg_mult'): self._bh_dmg_mult = {}
                                _eid = id(e)
                                if self.mt % 6 == 0:
                                    _mult = self._bh_dmg_mult.get(_eid, 1)
                                    _dmg = min(1000, _mult)
                                    e.take_damage(_dmg)
                                    self._bh_dmg_mult[_eid] = min(1000, _mult * 2)
                if self.mt % 5 == 0: self.ps.emit(bx + random.randint(-20,20), by + random.randint(-20,20), 3, (100,0,150))
            # Star fall: random meteors
            if getattr(self.player, '_star_fall_timer', 0) > 0:
                self.player._star_fall_timer -= 1
                sf_lv = getattr(self.player, '_star_fall_lv', 1)
                interval = {1:24, 2:16, 3:10}.get(sf_lv, 24)
                hit_radius = {1:60, 2:80, 3:100}.get(sf_lv, 60)
                if self.mt % interval == 0:
                    sx = random.randint(40, WIDTH - 40)
                    dmg_mult = {1:2, 2:3, 3:5}.get(sf_lv, 2)
                    for e in self.enemies:
                        if e.alive and abs(e.x - sx) < hit_radius:
                            e.take_damage(self.player.atk * dmg_mult)
                    self.ps.emit(sx, HEIGHT//2, 15, (255,200,100))
                    self.shockwaves.append(Shockwave(sx, HEIGHT//2, hit_radius, (255,200,100), 4, self.player.atk))
                    # Lv3: extra explosion
                    if sf_lv >= 3:
                        self.shockwaves.append(Shockwave(sx, HEIGHT//2, hit_radius * 2, (255,150,50), 3, self.player.atk * 2))
            # Sword aura: rotating damage around player
            if getattr(self.player, '_sword_aura_timer', 0) > 0:
                self.player._sword_aura_timer -= 1
                sa_lv = getattr(self.player, '_sword_aura_lv', 1)
                sa_blades = getattr(self.player, '_sword_aura_blades', 3)
                sa_dmg_mult = {1:0.5, 2:1.0, 3:2.0}.get(sa_lv, 0.5)
                sa_hit_r = {1:30, 2:40, 3:50}.get(sa_lv, 30)
                if self.mt % 10 == 0:
                    ang = (self.mt * 0.1) % (2 * math.pi)
                    for i in range(sa_blades):
                        a = ang + i * (2 * math.pi / sa_blades)
                        ax = self.player.x + int(math.cos(a) * 70)
                        ay = self.player.y + int(math.sin(a) * 70)
                        for e in self.enemies:
                            if e.alive and math.hypot(e.x - ax, e.y - ay) < sa_hit_r:
                                e.take_damage(max(2, int(self.player.atk * sa_dmg_mult)))
                        self.ps.emit(ax, ay, 3, (255,255,200))
                    if sa_lv >= 3 and self.mt % 60 == 0:
                        self.shockwaves.append(Shockwave(self.player.x, self.player.y, 100, (255,255,200), 3, self.player.atk))
            # Void Storm: spawn attracting vortices and fire ring bullets
            if getattr(self.player, '_void_storm_timer', 0) > 0:
                self.player._void_storm_timer -= 1
                vs_lv = getattr(self.player, '_void_storm_lv', 1)
                cx, cy = WIDTH//2, HEIGHT//2
                if self.mt % 60 == 0:
                    if len(self.vortices) < 200:
                        self.vortices.append(VoidVortex(cx + random.randint(-80, 80), cy + random.randint(-60, 60), radius=240, strength=12, life=180, damage=max(1, getattr(self.player, 'atk', 1)), pb=self.pb, atk=getattr(self.player, 'atk', 1), shockwaves=self.shockwaves, ShockwaveCls=Shockwave, gb=self.gb, game=self))
                # Ring bullets outward
                ring_interval = {1:20, 2:12, 3:6}.get(vs_lv, 20)
                if self.mt % ring_interval == 0:
                    self.sound.play('hit')
                    num_bullets = {1:12, 2:18, 3:24}.get(vs_lv, 12)
                    for bi in range(num_bullets):
                        ang = bi * (2 * math.pi / num_bullets) + self.mt * 0.02
                        bvx = math.cos(ang) * 5
                        bvy = math.sin(ang) * 5
                        b = Bullet(cx, cy, bvx, bvy, (180,50,255), 6, self.player.atk, True)
                        b._spiral_omega = 0.03  # spiral rotation
                        self.pb.append(b)
                if self.mt % 3 == 0:
                    for arm in range(3):
                        angle = (self.mt * 0.12 + arm * 2.094) % (2 * math.pi)
                        vx = cx + int(math.cos(angle) * 120)
                        vy = cy + int(math.sin(angle) * 120)
                        self.ps.emit(vx, vy, 3, (180,50,255))
                if self.mt % 20 == 0:
                    self.shockwaves.append(Shockwave(cx, cy, random.randint(80, 250), (150,0,255), 3, 0))

        # ===== Combo Runtime Effects =====
        _p = self.player
        cx, cy = WIDTH // 2, HEIGHT // 2

        if getattr(_p, '_combo_orbital_timer', 0) > 0:
            _p._combo_orbital_timer -= 1
            _p._combo_orbital_tick = getattr(_p, '_combo_orbital_tick', 0) + 1
            # Sweep laser across screen every 2 frames
            if _p._combo_orbital_tick % 2 == 0:
                sweep_x = int((_p._combo_orbital_tick * 8) % (WIDTH + 100) - 50)
                for e in self.enemies:
                    if e.alive and abs(e.x - sweep_x) < 60:
                        e.take_damage(max(5, _p.atk * 2))
                self.ps.emit(sweep_x, 0, 6, (255, 200, 0), speed_range=(1, 3), life_range=(5, 15), size=3)
                if _p._combo_orbital_tick % 10 == 0:
                    self.shockwaves.append(Shockwave(sweep_x, cy, 80, (255, 200, 0), 3, _p.atk))

        if getattr(_p, '_combo_plasma_timer', 0) > 0:
            _p._combo_plasma_timer -= 1
            if _p._combo_plasma_timer <= 0:
                _p.shoot_cd_max = getattr(_p, '_combo_plasma_restore_cd', 15)

        if getattr(_p, '_combo_emp_timer', 0) > 0:
            _p._combo_emp_timer -= 1
            _p._combo_emp_tick = getattr(_p, '_combo_emp_tick', 0) + 1
            if _p._combo_emp_tick % 15 == 0:  # every 0.25s
                targets = [e for e in self.enemies if e.alive]
                if targets:
                    t = random.choice(targets)
                    t.take_damage(max(5, _p.atk))
                    t.stun_timer = max(getattr(t, 'stun_timer', 0), 30)
                    self.ps.emit(t.x, t.y, 20, [(0,255,200),(100,255,255),(200,255,200)], speed_range=(2, 6), life_range=(10, 30), size=3)
                    self.shockwaves.append(Shockwave(t.x, t.y, 50, (0, 255, 200), 3, 0))
            if _p._combo_emp_tick % 4 == 0:
                self.ps.emit(random.randint(0, WIDTH), random.randint(0, HEIGHT), 3, [(0,200,255),(100,255,200)], speed_range=(1,4), life_range=(5,15), size=2)

        if getattr(_p, '_combo_barrier_timer', 0) > 0:
            _p._combo_barrier_timer -= 1
            _p._combo_barrier_tick = getattr(_p, '_combo_barrier_tick', 0) + 1
            if _p._combo_barrier_tick % 12 == 0:  # every 0.2s
                _p.hp = min(_p.max_hp, _p.hp + 2)
                if self.base_obj: self.base_obj.hp = min(self.base_obj.max_hp, self.base_obj.hp + 1)
            # Reflect enemy bullets
            if _p._combo_barrier_tick % 6 == 0:
                for eb in list(self.eb):
                    if eb.alive:
                        reflected = Bullet(eb.x, eb.y, -eb.vx * 1.5, -eb.vy * 1.5, (100, 200, 255), 8, max(5, _p.atk * 2), True)
                        self.pb.append(reflected)
                        eb.alive = False
                self.ps.emit(_p.x, _p.y, 5, [(100,200,255),(150,230,255),(200,240,255)], speed_range=(1,3), life_range=(8,18), size=2)

        if getattr(_p, '_combo_abyss_timer', 0) > 0:
            _p._combo_abyss_timer -= 1
            if _p._combo_abyss_timer <= 0:
                _p.speed = getattr(_p, '_combo_abyss_orig_speed', 2.5)
                _p.atk = max(1, _p.atk // 5)
            if self.mt % 6 == 0:
                self.ps.emit(_p.x + random.randint(-25, 25), _p.y + random.randint(-25, 25), 5, [(255,50,0),(255,100,0),(255,150,0),(200,0,0)], speed_range=(1,4), life_range=(8,20), size=3)

        if getattr(_p, '_combo_toxic_timer', 0) > 0:
            _p._combo_toxic_timer -= 1
            _p._combo_toxic_tick = getattr(_p, '_combo_toxic_tick', 0) + 1
            if _p._combo_toxic_tick % 30 == 0:  # every 0.5s
                for e in self.enemies:
                    if e.alive:
                        e.poison_dps = min(20, getattr(e, 'poison_dps', 0) + 1)
                        e.poison_timer = max(getattr(e, 'poison_timer', 0), 60)
            if self.mt % 8 == 0:
                self.ps.emit(random.randint(0, WIDTH), random.randint(0, HEIGHT), 4, [(0,200,0),(0,255,0),(100,255,100),(0,150,0)], speed_range=(1,3), life_range=(10,25), size=2)

        # combo_ice_laser: sweeping freeze laser
        if getattr(_p, '_combo_icelaser_timer', 0) > 0:
            _p._combo_icelaser_timer -= 1
            _p._combo_icelaser_tick = getattr(_p, '_combo_icelaser_tick', 0) + 1
            if _p._combo_icelaser_tick % 3 == 0:
                sweep_x = int((_p._combo_icelaser_tick * 12) % (WIDTH + 100) - 50)
                for e in self.enemies:
                    if e.alive and abs(e.x - sweep_x) < 50:
                        e.take_damage(max(3, _p.atk))
                        e.freeze_timer = max(getattr(e, 'freeze_timer', 0), 30)
                        e.slow_mult = min(getattr(e, 'slow_mult', 1.0), 0.2)
                        e.slow_timer = max(getattr(e, 'slow_timer', 0), 30)
                self.ps.emit(sweep_x, 0, 5, (100, 200, 255), speed_range=(1, 3), life_range=(5, 12), size=3)
                if _p._combo_icelaser_tick % 12 == 0:
                    self.shockwaves.append(Shockwave(sweep_x, cy, 70, (100, 200, 255), 3, _p.atk))

        # combo_holy_tornado: persistent tornado with healing
        if getattr(_p, '_combo_holytornado_timer', 0) > 0:
            _p._combo_holytornado_timer -= 1
            _p._combo_holytornado_tick = getattr(_p, '_combo_holytornado_tick', 0) + 1
            if _p._combo_holytornado_tick % 15 == 0:
                # Tornado damages and pushes enemies
                for e in self.enemies:
                    if e.alive and math.hypot(e.x - _p.x, e.y - _p.y) < 250:
                        e.take_damage(max(3, _p.atk))
                        e.y -= 30
                # Heal player
                _p.hp = min(_p.max_hp, _p.hp + 1)
            if _p._combo_holytornado_tick % 4 == 0:
                ang = (_p._combo_holytornado_tick * 0.2) % (2 * math.pi)
                for arm in range(3):
                    a = ang + arm * 2.094
                    ax = _p.x + int(math.cos(a) * 80)
                    ay = _p.y + int(math.sin(a) * 80)
                    self.ps.emit(ax, ay, 2, (255, 255, 200))

        # combo_star_sword: meteor rain + rotating sword
        if getattr(_p, '_combo_starsword_timer', 0) > 0:
            _p._combo_starsword_timer -= 1
            _p._combo_starsword_tick = getattr(_p, '_combo_starsword_tick', 0) + 1
            # Meteor rain: every 10 frames
            if _p._combo_starsword_tick % 10 == 0:
                sx = random.randint(40, WIDTH - 40)
                for e in self.enemies:
                    if e.alive and abs(e.x - sx) < 100:
                        e.take_damage(max(5, _p.atk * 2))
                self.ps.emit(sx, cy, 12, (255, 220, 100))
                self.shockwaves.append(Shockwave(sx, cy, 100, (255, 220, 100), 3, _p.atk))
            # Rotating sword: every 8 frames
            if _p._combo_starsword_tick % 8 == 0:
                ang = (_p._combo_starsword_tick * 0.15) % (2 * math.pi)
                for blade in range(5):
                    a = ang + blade * (2 * math.pi / 5)
                    ax = _p.x + int(math.cos(a) * 120)
                    ay = _p.y + int(math.sin(a) * 120)
                    for e in self.enemies:
                        if e.alive and math.hypot(e.x - ax, e.y - ay) < 60:
                            e.take_damage(max(3, _p.atk))
                    self.ps.emit(ax, ay, 5, [(255,255,200),(255,220,100),(255,255,255)], speed_range=(1,4), life_range=(8,20), size=3)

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
                    dr['shoot_cd'] = 15 if dr.get('_combo_plasma') else 60  # combo drones shoot 4x faster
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

        if self.state==Game.SDC:
            self.duel_countdown -= 1
            if self.duel_countdown <= 0:
                self.state = Game.SDP
            return
        if self.state==Game.SDP: self._update_duel(); return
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
            _clone_active = self.player.clone_count > 0
            if getattr(self.player, '_super_clone_boost', False) and self.player.clone_timer > 0:
                _clone_active = True
            if _clone_active and self.player.clone_timer > 0:
                if not hasattr(self.player, '_clone_shoot_cd'): self.player._clone_shoot_cd = 0
                _clone_cd_max = max(3, 30 - self.player.atk_speed)
                if getattr(self.player, '_super_clone_boost', False):
                    _clone_cd_max = max(1, _clone_cd_max // 2)
                if self.player._clone_shoot_cd > 0: self.player._clone_shoot_cd -= 1
                if self.player._clone_shoot_cd <= 0:
                    self.player._clone_shoot_cd = _clone_cd_max
                    bc = getattr(self.player, 'fighter_bullet_color', NEON_CYAN)
                    _clone_dmg = max(1, self.player.atk // 2) if getattr(self.player, '_super_clone_boost', False) else 1
                    for cx, cy in self.player.clones:
                        b = Bullet(int(cx), int(cy), 0, -4.8, bc, 9, _clone_dmg, True)
                        if self.player.pierce > 0: b.pierce = True; b.pierce_count = {1:1,2:9999,3:9999,4:9999}.get(self.player.pierce, 1); b.pierce_split = (self.player.pierce >= 2)
                        if self.player.homing > 0: b.homing = self.player.homing
                        if self.player.big_bomb > 0: b.explosive = True
                        if self.player.freeze > 0: b.freeze = self.player.freeze
                        if self.player.knockback > 0: b.knockback = self.player.knockback
                        if self.player.bounce > 0: b.bounce = True
                        if self.player.vampire > 0: b.vampire = self.player.vampire
                        if self.player.stun > 0: b.stun = self.player.stun
                        _w = self.wave; _ch = 1
                        _uc = self.upgrade_counts
                        if _ch == 1:
                            if _uc.get('c1_armor_break',0) > 0: b.armor_break = _uc['c1_armor_break']
                            if _uc.get('c1_chain',0) > 0: b.chain = _uc['c1_chain']
                            if _uc.get('c1_mark',0) > 0: b.mark = _uc['c1_mark']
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
        if not self.player: return
        # Update all enemies
        eb_new=[]
        for e in list(self.enemies):
            e.update(self.enemies, self.player)
            # Void Eye pull effect: smooth pull movement
            if getattr(e, '_void_pull_timer', 0) > 0:
                e._void_pull_timer -= 1
                e.x += e._void_pull_x / 15
                e.y += e._void_pull_y / 15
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
                    # Stunner: stun player on contact
                    if e.etype == 'stunner' and self.player and self.player.alive:
                        self.player.stun_timer = max(getattr(self.player, 'stun_timer', 0), 30)
                    # Vampire: heal on contact
                    if e.etype == 'vampire':
                        e.hp = min(e.max_hp, e.hp + 2)
                    # Iron: reduce incoming bullet damage
                    if e.etype == 'iron':
                        e.invincible = max(getattr(e,'invincible',0), 5)
                    _base_old_hp = self.base_obj.hp
                    self.base_obj.take_damage(e.contact_dmg)
                    # 防御超之变基地特效
                    if self.base_obj.hp == _base_old_hp:
                        # 免疫了
                        self.sound.play('super_shld')
                        self.ps.emit(e.x, self.base_obj.y, 12, [(100,200,255),(150,220,255)], speed_range=(2,5), life_range=(10,20), size=3)
                        if len(self.floating) < Game.MAX_FLOATING:
                            self.floating.append(FloatingText(e.x, self.base_obj.y-20, '基地免疫!', (100, 200, 255), 18, 30))
                    elif self.base_obj.hp < _base_old_hp and (_base_old_hp - self.base_obj.hp) < e.contact_dmg:
                        self.sound.play('super_shld')
                        if len(self.floating) < Game.MAX_FLOATING:
                            self.floating.append(FloatingText(e.x, self.base_obj.y-20, '基地减伤!', (100, 180, 255), 16, 25))
                    e.take_damage(1)
                    self.ps.emit(e.x, e.y, 5, NEON_ORANGE)
                    dy = e.y - self.base_obj.y; dx = e.x - self.base_obj.x
                    l = math.hypot(dx, dy)
                    if l > 0: e.y += dy / l * 200; e.x += dx / l * 200
                    else: e.y -= 200
                    if self.base_obj.hp <= 0: self.game_over = True; self.state = Game.SGO; return
        
        # Update bullets + trail particles
        for b in self.pb:
            b.update(self.enemies)
            if b.alive and b.friendly and getattr(b, '_trail_tick', 0) % 3 == 0:
                self.ps.emit(b.x, b.y, 1, b.color, speed_range=(0,1), life_range=(3,8), size=1)
        # Void Eye: all player bullets get 0.2 homing toward void-marked enemy
        if getattr(self.player, 'void_eye', 0) > 0 and getattr(self.player, '_void_target', None):
            vt = self.player._void_target
            if getattr(vt, 'alive', False):
                for b in self.pb:
                    if b.alive and b.friendly:
                        dx = vt.x - b.x; dy = vt.y - b.y
                        d = max(1, math.hypot(dx, dy))
                        b.vx += (dx / d) * 0.2; b.vy += (dy / d) * 0.2
                        spd = math.hypot(b.vx, b.vy)
                        if spd > 10: b.vx = b.vx / spd * 10; b.vy = b.vy / spd * 10
            else:
                self.player._void_target = None
        dead_pb=[b for b in self.pb if not b.alive]; self.pb=[b for b in self.pb if b.alive]
        for b in dead_pb: self.bullet_pool.release(b)
        for b in self.eb: b.update(None)
        dead_eb=[b for b in self.eb if not b.alive]; self.eb=[b for b in self.eb if b.alive]
        for b in dead_eb: self.bullet_pool.release(b)
        
        # 质变I子弹更新: 分裂(风暴) + 冰痕(冰霜)
        for b in self.pb:
            if not b.alive: continue
            if getattr(b, '_mut1_split', False):
                b._mut1_age = getattr(b, '_mut1_age', 0) + 1
                # 风暴之翼质变III: 0.1秒(6帧)后分裂成5枚
                _is_storm_m3 = (getattr(self.player, 'fighter_type', -1) == 5 and getattr(self.player, 'mutation', 0) >= 3)
                _split_delay = 6 if _is_storm_m3 else 12
                if b._mut1_age >= _split_delay and b._mut1_age % _split_delay == 0:
                    b._mut1_split = False
                    _split_angles = [-40, -20, 20, 40] if _is_storm_m3 else [-20, 20]
                    for _ang_deg in _split_angles:
                        _ang = math.radians(_ang_deg)
                        _spd = math.hypot(b.vx, b.vy)
                        _dir = math.atan2(b.vx, -b.vy)
                        _nd = _dir + _ang
                        _nvx = math.sin(_nd) * _spd
                        _nvy = -math.cos(_nd) * _spd
                        _nb = self.gb(b.x, b.y, _nvx, _nvy, b.color, b.size, b.damage, True)
                        self.pb.append(_nb)
                    self.ps.emit(b.x, b.y, 6, b.color)
            if getattr(b, '_mut1_ice_trail', False) and self.mt % 8 == 0:
                for _ie in self.enemies:
                    if _ie.alive and math.hypot(_ie.x-b.x, _ie.y-b.y) < 40:
                        _ie.slow_mult = min(getattr(_ie,'slow_mult',1.0), 0.4)
                        _ie.slow_timer = max(getattr(_ie,'slow_timer',0), 30)
        # 质变I自动导弹(机械)
        if getattr(self.player, '_mut1_auto_missile', False) and self.mt % 180 == 0:
            for _mi in range(2):
                _mx = self.player.x + random.randint(-20, 20)
                _tb = Bullet(_mx, self.player.y - 10, random.uniform(-1,1), -6, (180,180,200), 8, max(2, self.player.atk), True)
                _tb.homing = 2
                self.pb.append(_tb)
            self.ps.emit(self.player.x, self.player.y, 5, (180,180,200))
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
            if not any(getattr(vx, "exploded", False) for vx in self.vortices):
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
        if len(self.pb) >= Game.MAX_BULLETS:
            self.player.shoot_cd = 3  # back off briefly to avoid frame-by-frame spinning
            return
        # 30 frames = 0.5 seconds initial interval
        # 超质变·射速: 强制一帧一发; 高攻速(>=5)也允许一帧一发避免断续
        if self.player.super_mut == 1 or self.player.atk_speed >= 5:
            _shoot_min = 0
        else:
            _shoot_min = 1
        self.player.shoot_cd=max(_shoot_min,int(self.player.shoot_cd_max*(0.85**self.player.atk_speed)))
        bx=self.player.x;by=self.player.y-self.player.h//2
        bc=getattr(self.player,'fighter_bullet_color',NEON_CYAN)
        _base_dmg = self.player.atk
        # 超质变·伤害: 伤害x5, 至少10
        if self.player.super_mut == 3:
            _base_dmg = max(10, _base_dmg * 5)
        # 超质变·爆炸: 伤害x2
        if self.player.super_mut == 4:
            _base_dmg *= 2
        _bx_off = random.uniform(-1.5, 1.5) if self.player.atk_speed >= 6 else 0
        _bvx = random.uniform(-0.2, 0.2) if self.player.atk_speed >= 6 else 0
        _bvy = -4.8 + random.uniform(-0.15, 0.15) if self.player.atk_speed >= 6 else -4.8
        b=self.gb(bx+_bx_off,by,_bvx,_bvy,bc,_calc_bullet_size(self.player.big_shot),_base_dmg,True)
        # 超质变·爆炸: 每发子弹全屏伤害
        if self.player.super_mut == 4:
            b.explosive = True
            b._big_explode = WIDTH
            b._super_explosion = True
        if self.player.pierce>0: b.pierce=True; b.pierce_count={1:1,2:9999,3:9999,4:9999}.get(self.player.pierce,1); b.pierce_split=(self.player.pierce>=2)
        if self.player.homing>0: b.homing=self.player.homing
        if self.player.big_bomb>0: b.explosive=True
        if getattr(self.player, '_super_explosion', False): b._super_explosion = True
        if self.player.freeze>0: b.freeze=self.player.freeze
        if self.player.knockback>0: b.knockback=self.player.knockback
        if self.player.bounce>0: b.bounce=True

        if self.player.vampire>0: b.vampire=self.player.vampire
        if self.player.stun>0: b.stun=self.player.stun
        # 质变I 子弹属性
        if getattr(self.player, '_mut1_infinite_pierce', False):
            b.pierce = True; b.pierce_count = 9999
        if getattr(self.player, '_mut1_ice_trail', False):
            b._mut1_ice_trail = True
        if getattr(self.player, '_mut1_fire_zone', False):
            b._mut1_fire_zone = True
        if getattr(self.player, '_mut1_split', False):
            b._mut1_age = 0; b._mut1_split = True
        if getattr(self.player, '_mut1_heal_hit', 0) > 0:
            b._mut1_heal_hit = self.player._mut1_heal_hit
        if getattr(self.player, '_mut1_aoe_hit', 0) > 0:
            b._mut1_aoe_hit = self.player._mut1_aoe_hit
        _w = self.wave; _ch = 1
        _uc = self.upgrade_counts
        if _ch == 1:
            if _uc.get('c1_armor_break',0) > 0: b.armor_break = _uc['c1_armor_break']
            if _uc.get('c1_chain',0) > 0: b.chain = _uc['c1_chain']
            if _uc.get('c1_mark',0) > 0: b.mark = _uc['c1_mark']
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
        # 超质变·射速: 枪口火花特效
        if self.player.super_mut == 1:
            if self.mt % 3 == 0:  # 每3帧一次火花
                self.ps.emit(bx, by + 5, 4, [(255,80,80),(255,150,0),(255,255,100)], speed_range=(2,5), life_range=(5,12), size=2)
            if self.mt % 6 == 0:
                self.sound.play('super_fire')
        # 超质变·弹幕: 每发子弹附带-45到45度10发散弹 + 彩色粒子
        if self.player.super_mut == 2:
            self.sound.play('super_burst')
            self.ps.emit(bx, by, 8, [(255,100,255),(150,0,255),(255,0,200),(100,200,255)], speed_range=(2,6), life_range=(8,18), size=2)
            for _i in range(10):
                if len(self.pb) >= Game.MAX_BULLETS: break
                _ang = math.radians(random.uniform(-45, 45))
                _spd = 5.0
                _vx = math.sin(_ang) * _spd
                _vy = -math.cos(_ang) * _spd
                _sb = self.gb(bx, by, _vx, _vy, bc, 6, self.player.atk, True)
                self.pb.append(_sb)
        # 超质变·伤害: 非BOSS10%秒杀 + 猒红子弹尾迹
        if self.player.super_mut == 3:
            b._super_instant_kill = True
            b.color = (255, 50, 0)  # 深红色子弹
            if self.mt % 4 == 0:
                self.ps.emit(bx, by - 5, 3, [(255,0,0),(200,0,0),(255,80,0)], speed_range=(1,3), life_range=(5,10), size=2)
        # 超质变·爆炸: 火焰尾迹特效
        if self.player.super_mut == 4:
            if self.mt % 2 == 0:
                self.ps.emit(bx, by, 5, [(255,100,0),(255,50,0),(255,200,0),(200,80,0)], speed_range=(1,4), life_range=(6,14), size=3)
        if self.player.shield_shot == 1:
            # Lv1: -20度和+20度各发射2枚子弹(4发)，无主弹
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)  # 归还到对象池
            for ang_deg in [-20, 20]:
                if len(self.pb) >= Game.MAX_BULLETS: break
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                for _ in range(2):
                    if len(self.pb) >= Game.MAX_BULLETS: break
                    sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                    if getattr(self.player, '_mut1_split', False): sb._mut1_age = 0; sb._mut1_split = True
                    if getattr(self.player, '_mut1_heal_hit', 0) > 0: sb._mut1_heal_hit = self.player._mut1_heal_hit
                    if getattr(self.player, '_mut1_aoe_hit', 0) > 0: sb._mut1_aoe_hit = self.player._mut1_aoe_hit
                    if getattr(self.player, '_mut1_ice_trail', False): sb._mut1_ice_trail = True
                    if getattr(self.player, '_mut1_fire_zone', False): sb._mut1_fire_zone = True
                    sb.homing = self.player.homing
                    sb.knockback = 2
                    self.pb.append(sb)
        elif self.player.shield_shot == 2:
            # Lv2: -20/0/+20度各1发(3发)，无主弹
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)  # 归还到对象池
            for ang_deg in [-20, 0, 20]:
                if len(self.pb) >= Game.MAX_BULLETS: break
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                if getattr(self.player, '_mut1_split', False): sb._mut1_age = 0; sb._mut1_split = True
                if getattr(self.player, '_mut1_heal_hit', 0) > 0: sb._mut1_heal_hit = self.player._mut1_heal_hit
                if getattr(self.player, '_mut1_aoe_hit', 0) > 0: sb._mut1_aoe_hit = self.player._mut1_aoe_hit
                if getattr(self.player, '_mut1_ice_trail', False): sb._mut1_ice_trail = True
                if getattr(self.player, '_mut1_fire_zone', False): sb._mut1_fire_zone = True
                sb.homing = self.player.homing
                sb.knockback = 3
                self.pb.append(sb)
        elif self.player.shield_shot >= 99:
            # 弹幕超之变: 10枚子弹 -45~45度密集发射
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)
            for ang_deg in [-45, -35, -25, -15, -5, 5, 15, 25, 35, 45]:
                if len(self.pb) >= Game.MAX_BULLETS: break
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                if getattr(self.player, '_mut1_split', False): sb._mut1_age = 0; sb._mut1_split = True
                if getattr(self.player, '_mut1_heal_hit', 0) > 0: sb._mut1_heal_hit = self.player._mut1_heal_hit
                if getattr(self.player, '_mut1_aoe_hit', 0) > 0: sb._mut1_aoe_hit = self.player._mut1_aoe_hit
                if getattr(self.player, '_mut1_ice_trail', False): sb._mut1_ice_trail = True
                if getattr(self.player, '_mut1_fire_zone', False): sb._mut1_fire_zone = True
                sb.homing = self.player.homing
                sb.knockback = 3
                self.pb.append(sb)
        elif self.player.shield_shot >= 3:
            # Lv3: 一次发射5枚子弹，无主弹
            old_b = self.pb.pop()  # remove main bullet
            self.bullet_pool.release(old_b)  # 归还到对象池
            for ang_deg in [-24, -12, 0, 12, 24]:
                if len(self.pb) >= Game.MAX_BULLETS: break
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 4.8; vy = -math.cos(ang) * 4.8
                sb = self.gb(bx, by, vx, vy, bc, 9, 1, True)
                if getattr(self.player, '_mut1_split', False): sb._mut1_age = 0; sb._mut1_split = True
                if getattr(self.player, '_mut1_heal_hit', 0) > 0: sb._mut1_heal_hit = self.player._mut1_heal_hit
                if getattr(self.player, '_mut1_aoe_hit', 0) > 0: sb._mut1_aoe_hit = self.player._mut1_aoe_hit
                if getattr(self.player, '_mut1_ice_trail', False): sb._mut1_ice_trail = True
                if getattr(self.player, '_mut1_fire_zone', False): sb._mut1_fire_zone = True
                sb.homing = self.player.homing
                sb.knockback = 3
                self.pb.append(sb)

        # Holy Baptism - fire bullets at all enemies every 2 seconds

        # 一级质变大招：仅雷霆战机(ft=0)射击时5%概率触发弹幕风暴
        if self.player.fighter_type == 0 and self.player.mutation >= 1 and getattr(self.player, 'mutation_proc_chance', 0) == 0:
            self.player.mutation_proc_chance = 5  # 初始5%
        if self.player.fighter_type == 0 and getattr(self.player, 'mutation_proc_chance', 0) > 0:
            if random.randint(1, 100) <= self.player.mutation_proc_chance:
                # 触发弹幕风暴
                _proc_count = 60 if self.player.mutation >= 4 else 30
                _proc_spread = 60 if self.player.mutation >= 4 else 90
                for i in range(_proc_count):
                    if len(self.pb) >= Game.MAX_BULLETS: break
                    ang_deg = -_proc_spread/2 + i * (_proc_spread / max(1, _proc_count - 1))
                    ang = math.radians(ang_deg)
                    vx = math.sin(ang) * 8
                    vy = -math.cos(ang) * 8
                    sb = self.gb(bx, by, vx, vy, bc, 6, self.player.atk, True)
                    self.pb.append(sb)
                self.player.mutation_proc_chance = 5  # 触发后归5%
            else:
                self.player.mutation_proc_chance = min(100, self.player.mutation_proc_chance + 1)  # 每次射击+1%
        # 雷霆战机质变大招：射击时概率触发超级弹幕风暴，每次射击后概率+5%，触发后归0
        if getattr(self.player, 'thunder_proc_chance', 0) > 0:
            if random.randint(1, 100) <= self.player.thunder_proc_chance:
                # 直接触发一次超级弹幕风暴
                _thunder_count = 120 if self.player.mutation >= 4 else 60
                _thunder_spread = 120 if self.player.mutation >= 4 else 90
                for i in range(_thunder_count):
                    if len(self.pb) >= Game.MAX_BULLETS: break
                    ang_deg = -_thunder_spread/2 + i * (_thunder_spread / max(1, _thunder_count - 1))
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
                _old_hp = self.player.hp
                was_invincible = self.player.invincible > 0
                self.player.take_damage(1)
                # 质变I重装: 50%反弹子弹
                if getattr(self.player, '_mut1_reflect_bullet', False):
                    self.player._mut1_reflect_bullet = False
                    _rb = Bullet(px, py, -b.vx*2, -b.vy*2, NEON_ORANGE, 8, max(2, self.player.atk*2), True)
                    self.pb.append(_rb)
                    self.ps.emit(px, py, 8, NEON_ORANGE)
                # 防御超之变特效
                if getattr(self.player, '_super_immune_fx', False):
                    self.player._super_immune_fx = False
                    self.sound.play('super_shld')
                    self.ps.emit(px, py, 15, [(100,200,255),(150,220,255),(200,240,255)], speed_range=(2,5), life_range=(10,25), size=3)
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(px, py-25, '免疫!', (100, 200, 255), 22, 35))
                    if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                        self.shockwaves.append(Shockwave(px, py, 40, (100, 200, 255), 4, 0))
                elif getattr(self.player, '_super_reduce_fx', False):
                    self.player._super_reduce_fx = False
                    self.sound.play('super_shld')
                    self.ps.emit(px, py, 8, [(100,180,255),(150,200,255)], speed_range=(1,3), life_range=(8,15), size=2)
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(px, py-25, '减伤!', (100, 180, 255), 18, 25))
                elif not was_invincible and self.player.hp < _old_hp:
                    self.sound.play('hurt')
                    self.ps.emit(px,py,15,[(255,0,0),(255,50,50),(255,100,100),(200,0,0)],speed_range=(2,6),life_range=(10,25),size=3)
                    self.trigger_flash((255,0,0), 12); self.trigger_shake(6, 12)
                    # Danger vignette when low HP
                    if self.player.hp <= 2:
                        self.trigger_flash((255,0,0), 20)
                        self.trigger_shake(8, 15)
                        self.sound.play('hurt')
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
                if getattr(b, '_void_burst', False):
                    e.take_damage(1);self.sound.play('hit');self.ps.emit(e.x,e.y,8,NEON_ORANGE);self.ps.emit(e.x,e.y,4,WHITE);b.alive=False;continue
                self.sound.play('hit');self.ps.emit(e.x,e.y,8,NEON_ORANGE);self.ps.emit(e.x,e.y,4,WHITE)
                _has_ve = getattr(self.player, "void_eye", 0) > 0 if self.player else False
                if not _has_ve:
                    e.take_damage(eff_dmg)
                if len(self.floating) < Game.MAX_FLOATING:
                    self.floating.append(FloatingText(e.x,e.y-10,f'-{eff_dmg}',NEON_YELLOW,14))
                # Void Eye: any hit triggers mark + escalating damage + vortex
                _vt = getattr(self.player, "_void_target", None) if self.player else None
                if getattr(self.player, "void_eye", 0) > 0:
                    if _vt is not e:
                        self.player._void_target = e
                        self.player._void_dmg_mult = 1.0
                        self.floating.append(FloatingText(e.x, e.y-20, '\\u9501\\u5b9a', (180,50,255), 18, 40))
                    _mult = getattr(self.player, "_void_dmg_mult", 1.0)
                    eff_dmg = -(-int(eff_dmg * _mult) // 1)
                    self.player._void_dmg_mult = _mult * 2.5
                    e.stun_timer = max(getattr(e, "stun_timer", 0), 300)
                    vortex_dmg = eff_dmg if eff_dmg > 0 else max(1, getattr(self.player, "atk", 1))
                    if len(self.vortices) < 200:
                        self.vortices.append(VoidVortex(e.x, e.y, radius=200, strength=8, life=180, damage=vortex_dmg, pb=self.pb, atk=getattr(self.player, "atk", 1), shockwaves=self.shockwaves, ShockwaveCls=Shockwave, gb=self.gb, game=self))
                    self.ps.emit(e.x, e.y, 12, (180,50,255))
                # On death of void-marked enemy: pull nearby + re-mark
                if _vt is e and not e.alive:
                    self.player._void_target = None
                    self.player._void_dmg_mult = 1.0
                    for _oe in self.enemies:
                        if _oe.alive and _oe is not e:
                            _dx = e.x - _oe.x; _dy = e.y - _oe.y
                            _d = max(1, math.hypot(_dx, _dy))
                            if _d < 200:
                                _oe._void_pull_x = _dx / _d * 50
                                _oe._void_pull_y = _dy / _d * 50
                                _oe._void_pull_timer = 15
                    self.shockwaves.append(Shockwave(e.x, e.y, 120, (180,50,255), 4, 0))
                if b.freeze>0 and not ('immune_fb' in getattr(e, 'etype', '')):
                    freeze_dur = 150 if b.freeze==1 else 300  # Lv1:2.5s Lv2:5s
                    e.slow_mult = min(getattr(e, 'slow_mult', 1.0), 0.5 if b.freeze==1 else 0.4)
                    e.slow_timer = max(getattr(e, 'slow_timer', 0), freeze_dur)
                    # Ice freeze adds 10-second stun
                    e.stun_timer = max(getattr(e, 'stun_timer', 0), 600)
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
                # 超质变·伤害: 10%秒杀非BOSS + 音效+特效
                # 潜行超之变: 伏击首击10倍伤害
                # 质变I雷霆: 命中释放闪电链
                if getattr(self.player, '_mut1_chain_lightning', 0) > 0:
                    _cl_count = self.player._mut1_chain_lightning
                    _cl_targets = [oe for oe in self.enemies if oe is not e and oe.alive and math.hypot(oe.x-e.x, oe.y-e.y) < 150]
                    _cl_targets.sort(key=lambda c: math.hypot(c.x-e.x, c.y-e.y))
                    for _cl_e in _cl_targets[:_cl_count]:
                        _cl_e.take_damage(max(1, b.damage // 2))
                        self.ps.emit(_cl_e.x, _cl_e.y, 8, (100,200,255))
                # 质变I烈焰: 命中留下火焰区域
                if getattr(b, '_mut1_fire_zone', False):
                    for _fz_e in self.enemies:
                        if _fz_e is not e and _fz_e.alive and math.hypot(_fz_e.x-e.x, _fz_e.y-e.y) < 60:
                            _fz_e.take_damage(max(1, b.damage // 3))
                    self.ps.emit(e.x, e.y, 8, [(255,100,0),(255,50,0)])
                # 质变I暗夜: 命中对所有敌人1点伤害
                if getattr(b, '_mut1_aoe_hit', 0) > 0:
                    for _aoe_e in self.enemies:
                        if _aoe_e is not e and _aoe_e.alive:
                            _aoe_e.take_damage(b._mut1_aoe_hit)
                            self.ps.emit(_aoe_e.x, _aoe_e.y, 3, NEON_PINK)
                if getattr(self.player, '_super_stealth_strike', False):
                    eff_dmg *= 10
                    self.player._super_stealth_strike = False
                    self.ps.emit(e.x, e.y, 20, [(150,0,200),(200,100,255)])
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(e.x, e.y-25, '伏击!', (150,0,200), 24, 40))
                    self.trigger_shake(5, 10)
                # 冰霜超之变: 冻结敌人5倍伤害
                if getattr(self.player, '_super_frozen_bonus', False) and getattr(e, 'freeze_timer', 0) > 0:
                    eff_dmg *= 5
                    self.ps.emit(e.x, e.y, 10, [(100,180,255),(200,240,255)])
                # 风暴超之变: 子弹命中吸附近敌人
                if getattr(self.player, '_super_gravity_pull', False):
                    for _gp in self.enemies:
                        if _gp is not e and _gp.alive and math.hypot(_gp.x-e.x, _gp.y-e.y) < 120:
                            _dx = e.x - _gp.x; _dy = e.y - _gp.y
                            _d = math.hypot(_dx, _dy)
                            if _d > 0: _gp.x += _dx/_d*8; _gp.y += _dy/_d*8
                if getattr(b, '_super_instant_kill', False) and not isinstance(e, Boss):
                    if random.random() < 0.10:
                        e.hp = 0
                        e.alive = False
                        self.sound.play('super_kill')
                        # 猒红爆炸特效
                        self.ps.emit(e.x, e.y, 25, [(255,0,0),(200,0,0),(255,50,50),(100,0,0)], speed_range=(2,7), life_range=(15,35), size=4)
                        self.ps.emit(e.x, e.y, 10, [(255,255,0),(255,200,0)], speed_range=(3,8), life_range=(10,20), size=3)
                        self.trigger_shake(3, 8)
                        if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                            self.shockwaves.append(Shockwave(e.x, e.y, 50, (255, 0, 0), 5, 0))
                        if len(self.floating) < Game.MAX_FLOATING:
                            self.floating.append(FloatingText(e.x, e.y-25, '秒杀!', (255, 0, 0), 26, 50))
                            self.floating.append(FloatingText(e.x, e.y-5, '☠', (255, 50, 50), 18, 35))
                if b.explosive:
                    max_r = getattr(b, '_big_explode', 0) or 50  # Flame mutation: 105px, default 50px
                    # 超质变·爆炸: 全屏伤害 + 音效+特效
                    if getattr(b, '_super_explosion', False):
                        self.sound.play('super_boom')
                        self.trigger_shake(6, 12)
                        self.trigger_flash((255, 150, 0), 6)
                        for _se in self.enemies:
                            if _se is not e and _se.alive:
                                _se.take_damage(b.damage)
                                self.ps.emit(_se.x, _se.y, 12, [(255,100,0),(255,50,0),(255,200,0)], speed_range=(2,5), life_range=(10,20), size=3)
                        max_r = WIDTH
                        # 全屏火焰粒子特效
                        self.ps.emit(b.x, b.y, 30, [(255,100,0),(255,50,0),(255,200,0),(200,80,0)], speed_range=(3,10), life_range=(15,35), size=4)
                    if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                        sw=Shockwave(b.x,b.y,max_r,NEON_ORANGE,max(1,b.damage//2),damage=b.damage)
                        self.shockwaves.append(sw)
                    self.ps.emit(b.x, b.y, 15, NEON_ORANGE)
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(b.x, b.y-20, '爆炸!', NEON_ORANGE, 14, 20))
                # 质变I圣光: 子弹命中回血
                if getattr(b, '_mut1_heal_hit', 0) > 0:
                    self.player.hp = min(self.player.max_hp, self.player.hp + b._mut1_heal_hit)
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
                if not e.alive and getattr(self.player, '_combo_abyss_timer', 0) > 0:
                    self.player.hp = self.player.max_hp
                if not e.alive:
                    self.combo+=1;self.combo_timer=120
                    if self.combo>self.max_combo: self.max_combo=self.combo
                    # Color-coded death explosion
                    _death_c = getattr(e, 'color', NEON_RED)
                    self.ps.emit(e.x, e.y, 12, [_death_c, (255,255,255), (min(255,_death_c[0]+80),min(255,_death_c[1]+80),min(255,_death_c[2]+80))], speed_range=(1,6), life_range=(10,25), size=3)
                    # Combo milestones
                    if self.combo == 10:
                        self.floating.append(FloatingText(e.x,e.y-30,'x10 COMBO!',NEON_YELLOW,22,60))
                        self.sound.play('hit')
                    elif self.combo == 25:
                        self.floating.append(FloatingText(e.x,e.y-30,'x25 FRENZY!',NEON_ORANGE,26,80))
                        self.trigger_shake(3,8)
                    elif self.combo == 50:
                        self.floating.append(FloatingText(e.x,e.y-30,'x50 INSANE!',(255,50,0),30,100))
                        self.trigger_shake(5,12)
                        self.sound.play('super_kill')
                    elif self.combo == 100:
                        self.floating.append(FloatingText(e.x,e.y-30,'x100 LEGENDARY!',(255,0,0),36,120))
                        self.trigger_shake(8,18)
                        self.trigger_flash((255,255,0),10)
                        self.sound.play('super_boom')
                        for r in range(20,200,20):
                            self.shockwaves.append(Shockwave(e.x,e.y,r,(255,200,0),4,0))
                    if len(self.floating) < Game.MAX_FLOATING:
                        self.floating.append(FloatingText(e.x,e.y-15,'+1',NEON_GREEN))
                    # ===== Explosion effect on enemy death =====
                    if isinstance(e, Boss):
                        # Boss: dramatic multi-stage explosion
                        for _delay in range(5):
                            _ox = e.x + random.randint(-30,30)
                            _oy = e.y + random.randint(-30,30)
                            self.ps.emit(_ox, _oy, 20, [NEON_ORANGE, NEON_RED, WHITE, NEON_YELLOW])
                        self.ps.emit(e.x, e.y, 40, [e.color, WHITE, NEON_YELLOW], speed_range=(2,8), life_range=(20,50), size=4)
                        if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                            self.shockwaves.append(Shockwave(e.x, e.y, 120, NEON_ORANGE, 5, 0))
                        if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                            self.shockwaves.append(Shockwave(e.x, e.y, 80, NEON_RED, 3, 0))
                        self.trigger_shake(10, 20)
                        self.trigger_flash((255,200,0), 8)
                    else:
                        exp_count = max(8, min(25, getattr(e, 'max_hp', 1) * 3))
                        self.ps.emit(e.x, e.y, exp_count, [e.color, NEON_ORANGE, WHITE, NEON_YELLOW])
                        self.ps.emit(e.x, e.y, 5, WHITE, speed_range=(2, 6), life_range=(10, 20), size=2)
                        if getattr(e, 'max_hp', 1) >= 4 and len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                            sw = Shockwave(e.x, e.y, 40, e.color, 3, 0)
                            self.shockwaves.append(sw)
                        self.trigger_shake(3, 5)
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
                    # Exploder: explosion on death
                    if e.etype == 'exploder':
                        for other in self.enemies:
                            if other.alive and other is not e and math.hypot(other.x-e.x,other.y-e.y) < 100:
                                other.take_damage(8)
                        if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                            self.shockwaves.append(Shockwave(e.x, e.y, 100, (255,100,0), 5, 5))
                        self.ps.emit(e.x, e.y, 30, (255,100,0))
                        self.trigger_shake(6, 12)
                    # Summoner: spawn grunts on death
                    if e.etype == 'summoner':
                        for _ in range(4):
                            if len(self.enemies) < Game.MAX_ENEMIES:
                                ne=Enemy('grunt',e.x+random.randint(-30,30),e.y+random.randint(-20,20),self.wave)
                                ne.hp=2;ne.max_hp=2;ne.contact_dmg=1;self.enemies.append(ne)
                        self.ps.emit(e.x, e.y, 15, (200,100,255))
                    # Phase: flash explosion on death
                    if e.etype == 'phase':
                        self.screen_flash_color = (0,255,255); self.screen_flash_timer = 10
                        self.shockwaves.append(Shockwave(e.x, e.y, 60, (0,255,255), 4, 0))
                    # Juggernaut: big explosion on death
                    if e.etype == 'juggernaut':
                        self.shockwaves.append(Shockwave(e.x, e.y, 120, (100,100,120), 5, 5))
                        self.ps.emit(e.x, e.y, 30, (150,150,180))
                        self.trigger_shake(8, 15)
                # Pierce handling
                if b.pierce:
                    # Pierce split (level 2+): spawn 2 bullets on each pierce
                    if getattr(b, 'pierce_split', False):
                        for ang_deg in [-20, 20]:
                            rad = math.radians(ang_deg)
                            nvx = math.sin(rad) * 7; nvy = -math.cos(rad) * 7
                            if True:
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
                            angle = i2 * (360 / count) + 45  # Lv1: 45/135/225/315 diagonal X
                            rad = math.radians(angle)
                            nvx = math.cos(rad) * 8; nvy = math.sin(rad) * 8
                            nb = Bullet(e.x, e.y, nvx, nvy, NEON_CYAN, 9, half_dmg, True)
                            nb.bounce = False
                            if self.player and self.player.homing > 0: nb.homing = self.player.homing
                            self.pb.append(nb)
        # Shockwaves vs enemies
        for sw in self.shockwaves:
            if not hasattr(sw, 'hit_blocks'): sw.hit_blocks = {}
            for e in self.enemies:
                if not e.alive: continue
                if not isinstance(sw, VoidShockwave) and isinstance(e, Boss): continue
                hit_now = sw.hit_test(e.x,e.y,e.w,e.h)
                if not hit_now: continue
                if isinstance(sw, VoidShockwave):
                    block = int(sw.radius // 50)
                    if sw.hit_blocks.get(id(e)) == block: continue
                    sw.hit_blocks[id(e)] = block
                else:
                    if id(e) in sw.hit_enemies: continue
                    sw.hit_enemies.add(id(e))
                dmg = sw.damage_at(e.x, e.y) if hasattr(sw, 'damage_at') else max(1, sw.damage)
                if dmg > 0:
                    e.take_damage(dmg)
                if not e.alive:
                    self.ps.emit(e.x,e.y,12,[e.color,NEON_ORANGE,WHITE])
                    if len(self.floating)<Game.MAX_FLOATING:
                        self.floating.append(FloatingText(e.x,e.y-15,'+1',NEON_GREEN))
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
                    if not e.alive:
                        self.ps.emit(e.x,e.y,15,[e.color,NEON_CYAN,WHITE])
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
        if not self.player: return
        # duel mode: use duel_rounds as effective wave so ultimates unlock
        _eff_wave = (self.duel_rounds * 15) if self.duel_mode else self.wave
        # Categorize available upgrades
        basic_pool = []
        passive_pool = []
        active_pool = []
        mutation_pool = []  # 质变词条独立池
        for uid, u in UPGRADE_POOL.items():
            cat = u.get('category', 'basic')
            cnt = self.upgrade_counts.get(uid, 0)
            max_lv = u.get('max', 999)
            if cnt >= max_lv: continue
            if cat == 'basic':
                chapter = 1
                if uid == 'damage_reduce':
                    if getattr(self.player, 'base_damage_reduce_pct', 0) >= 0.99: continue
                basic_pool.append((uid, u))
            elif cat == 'passive':
                if cnt == 0: passive_pool.append((uid, u))  # First time: always available
                elif cnt < max_lv and random.random() < 0.50: passive_pool.append((uid, u))  # Upgraded but not maxed: 50% chance
            elif cat == 'active':
                chapter = 1
                pass  # All skills available in chapter 1
                active_pool.append((uid, u))
            elif cat == 'ultimate':
                chapter = 1
                pass  # All ultimates available in chapter 1
                active_pool.append((uid, u))
            elif cat == 'mutation':
                _is_boss = (_eff_wave in BOSS_CONFIGS)
                _chapter = 1
                _ch_bonus = 0
                if _chapter >= 2: _ch_bonus += 0.05  # 第二章+5%
                if _chapter >= 3: _ch_bonus += 0.03  # 第三章+3%
                if uid == 'mutation_1' and self.player.mutation < 1:
                    _base = (0.15 if _is_boss else 0.10) + _ch_bonus
                    if random.random() < _base: mutation_pool.append((uid, u))
                elif uid == 'mutation_2' and self.player.mutation >= 1 and self.player.mutation < 2:
                    _base = (0.10 if _is_boss else 0.05) + _ch_bonus
                    if random.random() < _base: mutation_pool.append((uid, u))
                elif uid == 'mutation_3' and self.player.mutation >= 2 and self.player.mutation < 3:
                    _base = 0.03 + _ch_bonus
                    if random.random() < _base: mutation_pool.append((uid, u))
            elif cat == 'super_mutation':
                # Allow multiple super mutations
                _is_boss = (_eff_wave in BOSS_CONFIGS)
                _ch = 1
                _sm_bonus = (_ch - 1) * 0.005
                _chance = (0.05 if _is_boss else 0.005) + _sm_bonus
                if random.random() < _chance:
                    mutation_pool.append((uid, u))
                    chapter = 1
                    ch_req = 1
                    active_pool.append((uid, u))
        # 质变独立判定，不受其他词条概率影响
        mutation_option = mutation_pool[0][1] if mutation_pool else None
        _dbg_boss = 'BOSS' if (_eff_wave in BOSS_CONFIGS) else '普通'
        _dbg_m1 = f'pool有{len(mutation_pool)}个' if mutation_pool else '未命中'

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
        # 30% chance to replace one normal option with refresh
        if random.random() < 0.30 and len(self.ucc) > 0:
            refresh_option = {'name': '刷新词条', 'desc': '重新随机所有加成选项', 'category': 'refresh', 'cost': 0}
            self.ucc[random.randint(0, len(self.ucc)-1)] = refresh_option
        # 质变作为额外选项追加，不受刷新影响
        if mutation_option:
            self.ucc.append(mutation_option)
        self.ucs = 0
        self.state = Game.SUP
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
            elif '攻击力' in uname: self.player.atk += min(10, max(1, round(self.player.atk * 0.5)))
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
            elif '基地护甲' in uname or '科技护甲' in uname:
                if self.base_obj:
                    cur = self.base_obj.damage_reduce_pct
                    if cur < 0.01: self.base_obj.damage_reduce_pct = 0.20  # First upgrade: 20%
                    else: self.base_obj.damage_reduce_pct = min(0.99, cur + 0.05)
            # resist_expand removed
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
                # Passive chapter skills (c1_ only)
                if uid_key == 'c1_chain': pass  # applied via bullet attr
                elif uid_key == 'c1_armor_break': pass  # applied via bullet attr
                elif uid_key == 'c1_mark': pass  # applied via bullet attr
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
                self.player.mutation_proc_chance = 5  # 一级质变：大招触发概率从5%开始
                self.player.active_skills['mutation'] = 1
                if ft == 0:  # Thunder: 子弹命中释放3道闪电链
                    self.player._mut1_chain_lightning = 3
                    self.player.atk += 1
                elif ft == 1:  # Shadow: 子弹无限穿透且伤害不减
                    self.player.pierce = 4
                    self.player._mut1_infinite_pierce = True
                elif ft == 2:  # Heavy: 被攻击50%反弹子弹
                    self.player._mut1_reflect = 0.5
                    self.player.damage_reduce_pct = min(0.99, self.player.damage_reduce_pct + 0.10)
                elif ft == 3:  # Frost: 子弹移动留下冰霜轨迹
                    self.player._mut1_ice_trail = True
                    self.player.freeze = min(3, self.player.freeze + 1)
                elif ft == 4:  # Flame: 子弹命中留下火焰区域
                    self.player._mut1_fire_zone = True
                    self.player.atk += 2
                elif ft == 5:  # Storm: 子弹每60帧分裂成2颗 ±20度
                    self.player._mut1_split = True
                    self.player.atk += 1
                elif ft == 6:  # Holy: 子弹命中回复1HP
                    self.player._mut1_heal_hit = 1
                    self.player.regen_speed += 2
                elif ft == 7:  # Hunter: 子弹命中对所有敌人1点伤害
                    self.player._mut1_aoe_hit = 1
                    self.player.vampire = min(3, self.player.vampire + 1)
                elif ft == 8:  # Mech: 每3秒自动发射2颗导弹
                    self.player._mut1_auto_missile = True
                    self.player.atk += 1
                elif ft == 9:  # Ninja: 子弹弹跳+2 且伤害不减
                    self.player.bounce = max(self.player.bounce, 1)
                    self.player._mut1_bounce_bonus = True
                    self.player.pierce = min(4, self.player.pierce + 1)
                if ft == 0:  # Thunder: shoot x2
                    self.player.shoot_cd_max = max(1, self.player.shoot_cd_max // 2)
                elif ft == 1:  # Shadow: pierce+1 atk+1
                    self.player.pierce = min(4, self.player.pierce + 1)
                    self.player.atk += 1
                elif ft == 2:  # Heavy: damage reduce +10% atk+1
                    self.player.damage_reduce_pct = min(0.99, self.player.damage_reduce_pct + 0.1)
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
                    self.player.shoot_cd_max = max(1, self.player.shoot_cd_max // 2)
                    self.player.atk += 1
                elif ft == 9:  # Ninja: bounce=1 pierce+1
                    self.player.bounce = max(self.player.bounce, 1)
                    self.player.pierce = min(4, self.player.pierce + 1)
            elif uid_key == 'mutation_2':
                # Stage 2: Universal shoot x3 damage x3
                self.player.mutation = 2
                self.player.shoot_cd_max = max(1, self.player.shoot_cd_max // 3)
                self.player.atk *= 3
            elif uid_key == 'mutation_3':
                # Stage 3: Super ultimate upgrade per fighter
                self.player.mutation = 3
                self.player._mut3_ultimate = True  # 标记超级大招升级
                if ft == 0:  # Thunder: 超级弹幕风暴 - 120发 36度 伤害x2 触发3%+3%/次
                    self.player.atk += 3
                    self.player.thunder_proc_chance = 3
                elif ft == 1:  # Shadow: 超级暗影冲刺 - 突进10秒 速x10 秒杀非BOSS
                    self.player.pierce = min(4, self.player.pierce + 2)
                    self.player.atk += 3
                    self.player.speed += 1.0
                elif ft == 2:  # Heavy: 超级能量护盾 - 30秒 攻击x3
                    self.player.damage_reduce_pct = min(0.99, self.player.damage_reduce_pct + 0.2)
                    self.player.regen_speed += 5
                    self.player.regen_amount += 4
                    self.player.atk += 3
                    self.player.max_hp += 4
                    self.player.hp = self.player.max_hp
                elif ft == 3:  # Frost: 超级冰冻领域 - 15秒 被冻5倍伤害
                    self.player.freeze = min(3, self.player.freeze + 2)
                    self.player.atk += 3
                elif ft == 4:  # Flame: 超级陷石雨 - 100颗 伤害x5 爆炸x3
                    self.player.big_bomb = min(3, self.player.big_bomb + 2)
                    self.player.atk += 4
                elif ft == 5:  # Storm: 超级龙卷风 - 每5px一颗 伤害x3 击退x3
                    self.player.homing = min(3, self.player.homing + 2)
                    self.player.pierce = min(4, self.player.pierce + 2)
                    self.player.atk += 2
                    self.player.knockback = min(3, self.player.knockback + 2)
                elif ft == 6:  # Holy: 超级圣光洗礼 - 20伤害 完全治愈 击退
                    self.player.regen_speed += 6
                    self.player.regen_amount += 5
                    self.player.knockback = min(3, self.player.knockback + 2)
                    self.player.atk += 3
                elif ft == 7:  # Hunter: 超级暗影吸血 - 伤害x5 吸血x3 无敌5秒
                    self.player.vampire = min(3, self.player.vampire + 2)
                    self.player.speed += 1.5
                    self.player.atk += 4
                elif ft == 8:  # Mech: 超级机甲风暴 - 16架无人机 射速x3 伤害x3
                    self.player.shoot_cd_max = max(1, self.player.shoot_cd_max // 2)
                    self.player.atk += 3
                elif ft == 9:  # Ninja: 超级影分身 - 12个分身 子弹带追踪
                    self.player.bounce = 3
                    self.player.pierce = min(4, self.player.pierce + 2)
                    self.player.atk += 3
                    self.player.homing = min(3, self.player.homing + 2)
            elif uid_key == 'mutation_4':
                # Stage 4: Full stat boost + further ultimate upgrade
                self.player.mutation = 4
                self.player._mut4_ultimate = True  # 标记四级大招再升级
                self.player.shoot_cd_max = max(1, self.player.shoot_cd_max // 5)
                self.player.atk *= 5
                self.player.max_hp *= 3
                self.player.hp = self.player.max_hp
                self.player.speed += 2.0
                self.player.regen_speed += 5
                self.player.regen_amount += 5
                self.player.damage_reduce_pct = min(0.99, self.player.damage_reduce_pct + 0.15)
        elif cat == 'super_mutation':
            _sm_id = {'super_mut_firerate': 1, 'super_mut_barrage': 2,
                                       'super_mut_damage': 3, 'super_mut_explosion': 4,
                                       'super_mut_defense': 5}.get(uid_key, 0)
            if not hasattr(self.player, '_super_muts'): self.player._super_muts = []
            self.player._super_muts.append(_sm_id)
            self.player.super_mut = self.player._super_muts[-1]  # latest for display
            _px, _py = self.player.x, self.player.y
            # === Epic acquisition effects for ALL super mutations ===
            self.sound.play('super_acq')
            self.trigger_shake(12, 30)
            self.trigger_flash((255, 255, 255), 15)
            # Massive particle burst
            self.ps.emit(_px, _py, 60, [(255,255,255),(255,255,100),(100,255,255)], speed_range=(2,8), life_range=(30,60), size=4)
            # Shockwave ring
            if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                self.shockwaves.append(Shockwave(_px, _py, 200, (255,255,255), 5, 0))
            if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                self.shockwaves.append(Shockwave(_px, _py, 120, (255,255,100), 3, 0))
            if uid_key == 'super_mut_firerate':
                self.player.shoot_cd_max = 1
                self.floating.append(FloatingText(_px, _py - 80, '★射速超之变★', (255, 50, 50), 32, 150))
                self.floating.append(FloatingText(_px, _py - 50, '射速极限突破!', (255, 150, 150), 20, 90))
                self.ps.emit(_px, _py, 40, [(255,50,50),(255,100,0),(255,200,0)], speed_range=(3,9), life_range=(25,50), size=4)
                self.trigger_flash((255, 50, 50), 12)
                if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                    self.shockwaves.append(Shockwave(_px, _py, 150, (255, 50, 50), 6, 0))
            elif uid_key == 'super_mut_barrage':
                self.player.shield_shot = 99  # max out shield_shot, triggers 10-bullet spread
                self.player.shoot_cd_max = max(1, self.player.shoot_cd_max // 2)  # attack speed x2
                self.floating.append(FloatingText(_px, _py - 80, '★弹幕超之变★', (255, 100, 255), 32, 150))
                self.floating.append(FloatingText(_px, _py - 50, '弹幕风暴降临!', (200, 150, 255), 20, 90))
                self.ps.emit(_px, _py, 40, [(255,100,255),(150,0,255),(255,0,200)], speed_range=(3,9), life_range=(25,50), size=4)
                self.trigger_flash((255, 100, 255), 12)
                if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                    self.shockwaves.append(Shockwave(_px, _py, 150, (255, 100, 255), 6, 0))
            elif uid_key == 'super_mut_damage':
                self.player.atk = max(10, self.player.atk * 5)
                self.floating.append(FloatingText(_px, _py - 80, '★伤害超之变★', (255, 200, 0), 32, 150))
                self.floating.append(FloatingText(_px, _py - 50, '毁灭之力觉醒!', (255, 255, 0), 20, 90))
                self.ps.emit(_px, _py, 40, [(255,200,0),(255,100,0),(200,0,0)], speed_range=(3,9), life_range=(25,50), size=4)
                self.trigger_flash((255, 200, 0), 12)
                if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                    self.shockwaves.append(Shockwave(_px, _py, 150, (255, 200, 0), 6, 0))
            elif uid_key == 'super_mut_explosion':
                self.player.big_bomb = 99  # max out explosion
                self.player.atk *= 2
                self.player._super_explosion = True  # explosion covers entire screen
                self.floating.append(FloatingText(_px, _py - 80, '★爆炸超之变★', (255, 100, 0), 32, 150))
                self.floating.append(FloatingText(_px, _py - 50, '全屏毁灭启动!', (255, 200, 100), 20, 90))
                self.ps.emit(_px, _py, 40, [(255,100,0),(255,50,0),(255,200,0)], speed_range=(3,9), life_range=(25,50), size=4)
                self.trigger_flash((255, 100, 0), 12)
                if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                    self.shockwaves.append(Shockwave(_px, _py, 150, (255, 100, 0), 6, 0))
            elif uid_key == 'super_mut_defense':
                self.player.max_hp = -(-self.player.max_hp * 25 // 10)  # x2.5 向上取整
                self.player.hp = self.player.max_hp
                if self.base_obj:
                    self.base_obj.max_hp = -(-self.base_obj.max_hp * 25 // 10)
                    self.base_obj.hp = self.base_obj.max_hp
                    self.base_obj._super_mut_defense = True
                self.floating.append(FloatingText(_px, _py - 80, '★防御超之变★', (100, 200, 255), 32, 150))
                self.floating.append(FloatingText(_px, _py - 50, '不可摧毁的壁垒!', (150, 220, 255), 20, 90))
                self.ps.emit(_px, _py, 40, [(100,200,255),(50,150,255),(200,230,255)], speed_range=(3,9), life_range=(25,50), size=4)
                self.trigger_flash((100, 200, 255), 12)
                if len(self.shockwaves) < Game.MAX_SHOCKWAVES:
                    self.shockwaves.append(Shockwave(_px, _py, 150, (100, 200, 255), 6, 0))
                # Shield pulse on base
                if self.base_obj:
                    self.ps.emit(self.base_obj.x, self.base_obj.y, 30, [(100,200,255),(150,220,255)], speed_range=(1,4), life_range=(20,40), size=3)
            self.player.active_skills['super_mut'] = 1
        self.sound.play('upgrade')
        if cat in ('active', 'chapter_skill', 'super_mutation'):
            self.sound.play('super_acq')
        self.trigger_flash((0,255,100), 10)
        self.ps.emit(self.player.x, self.player.y, 25, [(0,255,100),(100,255,150),(200,255,200),(255,255,255)], speed_range=(1,5), life_range=(15,30), size=3)
        # In duel mode, record this upgrade so it persists across rounds
        if self.duel_mode:
            _save_player_upgrade(self.player, self._player_upgrades, uname, uid_key, cat)
        self.ucc=[];self.ucs=0
        # Check for skill merge after upgrade
        if uid_key: self._try_merge(uid_key)
        if self.duel_mode:
            self._start_duel()
        else:
            self.state=Game.SPA
            self.wave+=1;self._spawn_wave()
    def _try_merge(self, just_upgraded):
        """Check if just_upgraded skill can merge with another owned Lv2+ skill"""
        if not self.player: return
        owned = self.player.active_skills
        for combo_id, (sk_a, sk_b, name, desc, color) in SKILL_COMBOS.items():
            # Check if just_upgraded is one of the pair
            if just_upgraded not in (sk_a, sk_b): continue
            partner = sk_b if just_upgraded == sk_a else sk_a
            # Both must be Lv2+ and owned
            if owned.get(sk_a, 0) < 2 or owned.get(partner, 0) < 2: continue
            # Neither can already be a merged result
            if sk_a.startswith("combo_") or sk_b.startswith("combo_"): continue
            # Merge: remove both originals, add merged skill
            for s in (sk_a, sk_b):
                if s in owned: del owned[s]
                if s in self.player.active_cds: del self.player.active_cds[s]
            owned[combo_id] = 1
            self.player.active_cds[combo_id] = 0
            # Store merge info for activation
            self.player._combo_skills = getattr(self.player, "_combo_skills", {})
            self.player._combo_skills[combo_id] = (sk_a, sk_b)
            # Epic merge announcement
            px, py = self.player.x, self.player.y
            self.screen_flash_color = color; self.screen_flash_timer = 50
            self.trigger_shake(25, 60)
            for r in range(20, 700, 20):
                self.shockwaves.append(Shockwave(px, py, r, color, 6, 0))
            self.floating.append(FloatingText(px, py - 100, name, color, 44, 200))
            self.floating.append(FloatingText(px, py - 55, desc, (220, 220, 220), 16, 160))
            self.floating.append(FloatingText(px, py - 30, "MERGED!", (255, 255, 255), 28, 120))
            self.ps.emit(px, py, 100, [color, (255,255,255), (min(255,color[0]+100),min(255,color[1]+100),min(255,color[2]+100))],
                         speed_range=(2, 10), life_range=(40, 80), size=5)
            # Play appropriate sound
            if "storm" in combo_id or "rage" in combo_id or "apocalypse" in combo_id:
                self.sound.play("storm_s")
            elif "barrier" in combo_id or "shield" in combo_id:
                self.sound.play("shield")
            elif "bomb" in combo_id or "fusion" in combo_id or "meteor" in combo_id:
                self.sound.play("bomb_s")
            else:
                self.sound.play("super_acq")
            print(f"[MERGE] {sk_a} + {sk_b} -> {combo_id} ({name})")
            break  # Only one merge per upgrade

    def _click_active(self,pos):
        if not self.player or not self.player.alive: return
        mx,my=pos;skills=[k for k,v in self.player.active_skills.items() if v>0 and k!='mutation']
        if not skills: return
        bw=50;gap=5;total=len(skills)*(bw+gap)-gap
        sx=WIDTH//2-total//2;sy=HEIGHT-65
        for i,sk in enumerate(skills):
            bx=sx+i*(bw+gap)
            if bx<=mx<=bx+bw and sy<=my<=sy+bw: self._activate(sk);break
        # Restore enemies list after skill activation
    def _activate_combo(self, combo_id):
        """Activate a merged super skill"""
        info = SKILL_COMBOS.get(combo_id)
        if not info: return
        sk_a, sk_b, name, desc, color = info
        atk = self.player.atk
        cx, cy = WIDTH // 2, HEIGHT // 2
        px, py = self.player.x, self.player.y
        # Set cooldown (average of both originals" cooldowns)
        cd_map = {"a_freeze_zone":1500, "a_beam":900, "a_bomb":1800, "a_meteor":1800,
                  "a_tornado":1200, "a_holy_baptism":1800, "a_void_storm":1800,
                  "u_time_freeze":3600, "u_black_hole":3600, "u_orbital_laser":3600,
                  "u_fusion_strike":5400, "u_overclock_barrage":3600, "u_plasma_array":3600,
                  "u_emp_annihil":3600, "u_chain_storm":3600, "u_shield_matrix":5400,
                  "u_energy_absorb":1800, "u_abyss_devour":3600, "u_gene_surge":3600,
                  "u_spore_storm":3600, "u_toxin_nova":3600, "u_star_fall":3000, "u_sword_aura":2400}
        cd_a = cd_map.get(sk_a, 1800)
        cd_b = cd_map.get(sk_b, 1800)
        self.player.active_cds[combo_id] = max(600, (cd_a + cd_b) // 3)

        # ===== Epic activation effects =====
        self.screen_flash_color = color; self.screen_flash_timer = 50
        self.trigger_shake(25, 60)
        # Triple shockwave rings
        for r in range(20, 700, 20):
            self.shockwaves.append(Shockwave(cx, cy, r, color, 6, 0))
        for r in range(10, 500, 30):
            self.shockwaves.append(Shockwave(cx, cy, r, (255,255,255), 3, 0))
        # Combo name + description
        self.floating.append(FloatingText(cx, cy - 130, "COMBO!", (255,255,255), 36, 120))
        self.floating.append(FloatingText(cx, cy - 90, name, color, 48, 200))
        self.floating.append(FloatingText(cx, cy - 40, desc, (200, 200, 200), 16, 160))
        # Massive particle burst with color variation
        self.ps.emit(cx, cy, 120, [color, (255,255,255),
                     (min(255,color[0]+80),min(255,color[1]+80),min(255,color[2]+80)),
                     (max(0,color[0]-50),max(0,color[1]-50),max(0,color[2]-50))],
                     speed_range=(1, 12), life_range=(30, 90), size=5)

        # ========== combo_star_sword ==========
        if combo_id == "combo_star_sword":
            self.player._combo_starsword_timer = 480
            self.player._combo_starsword_tick = 0
            self.sound.play("storm_s")
            self.sound.play("slash_s")
            self.ps.emit(cx, cy, 80, [(255,220,100),(255,180,50),(255,255,200),(255,255,255)], speed_range=(3,10), life_range=(30,70), size=5)

        # ========== combo_ice_laser ==========
        elif combo_id == "combo_ice_laser":
            self.player._combo_icelaser_timer = 300
            self.player._combo_icelaser_tick = 0
            for e in self.enemies:
                if e.alive:
                    e.freeze_timer = max(getattr(e, "freeze_timer", 0), 300)
                    e.stun_timer = max(getattr(e, "stun_timer", 0), 300)
                    e.take_damage(atk * 3)
            self.sound.play("freeze_s")
            self.sound.play("laser")
            self.ps.emit(cx, cy, 80, [(100,200,255),(150,230,255),(200,240,255),(255,255,255)], speed_range=(2,8), life_range=(30,70), size=5)

        # ========== combo_meteor_bomb ==========
        elif combo_id == "combo_meteor_bomb":
            for e in self.enemies:
                if e.alive: e.take_damage(atk * 8)
            for eb in list(self.eb): self.bullet_pool.release(eb)
            self.eb.clear()
            for i in range(20):
                sx = random.randint(40, WIDTH - 40)
                sy = random.randint(40, HEIGHT - 40)
                self.shockwaves.append(Shockwave(sx, sy, 100, (255, 100, 0), 4, atk * 2))
                self.ps.emit(sx, sy, 15, [(255,100,0),(255,50,0),(255,200,0)], speed_range=(2,6), life_range=(15,30), size=4)
            self.sound.play("bomb_s")
            self.sound.play("super_boom")
            self.trigger_shake(18, 45)
            self.ps.emit(cx, cy, 100, [(255,100,0),(255,50,0),(255,200,0),(200,80,0)], speed_range=(2,10), life_range=(30,60), size=5)

        # ========== combo_holy_tornado ==========
        elif combo_id == "combo_holy_tornado":
            self.player._combo_holytornado_timer = 480
            self.player._combo_holytornado_tick = 0
            # Immediate: damage + knockback + heal
            for e in self.enemies:
                if e.alive:
                    e.take_damage(atk * 4)
                    e.y -= 100
            self.player.hp = min(self.player.max_hp, self.player.hp + 10)
            self.sound.play("storm_s")
            self.sound.play("heal_s")
            self.ps.emit(cx, cy, 80, [(255,255,200),(255,255,100),(200,200,150),(255,255,255)], speed_range=(2,8), life_range=(30,70), size=5)

    def _ch_lock(self, sk, req_ch):
        _w_ch = 1 if self.wave <= 50 else (2 if self.wave <= 100 else 3)
        if _w_ch != req_ch:
            self.floating.append(FloatingText(self.player.x, self.player.y-40, '\u7ae0\u8282\u9501\u5b9a', (150,150,150), 14, 30))
            self.player.active_cds[sk] = 30
            return False
        return True
    def _activate(self,sk):
        if self.player.active_cds.get(sk,0)>0: return
        # --- Merged skill handling ---
        if sk.startswith('combo_'):
            self._activate_combo(sk)
            return
        # In duel mode, temporarily add AI to enemies for skill targeting
        _saved_enemies = None
        if self.duel_mode and self.duel_ai and self.duel_ai.alive:
            _saved_enemies = self.enemies
            self.enemies = [self.duel_ai]
        cd_map={'a_shield':1200,'a_bomb':1800,'a_slow':1500,
                'a_beam':900,'a_dash':480,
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
                'a_void_storm':1800,}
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
        # 龙卷风冷却: Lv1=20s, Lv2=20s, Lv3=10s
        if sk == 'a_tornado':
            lv = self.player.active_skills.get(sk, 1)
            cd = 600 if lv >= 3 else 1200  # Lv1-2:20s, Lv3:10s
            self.player.active_cds[sk] = cd
        if sk=='a_shield':
            lv = self.player.active_skills.get(sk, 1)
            shield_dur = (300 + (lv - 1) * 300)  # Lv1:5s, Lv2:10s, Lv3:15s
            shield_cd = (2400 - (lv - 1) * 300)  # Lv1:40s, Lv2:35s, Lv3:30s
            # 四级质变: 突纩能量护盾
            if getattr(self.player, '_mut4_ultimate', False):
                shield_dur = 1800  # 30秒
                self.player.atk *= 3
                shield_cd = 1200
            elif getattr(self.player, '_mut3_ultimate', False):
                shield_dur = 1200  # 20秒
                self.player.atk *= 2
                shield_cd = 1500
            self.player.invincible = max(self.player.invincible, shield_dur)
            self.player.active_cds[sk] = shield_cd
        elif sk=='a_bomb':
            lv = self.player.active_skills.get(sk, 1)
            bomb_dmg = 15 + (lv - 1) * 10  # Lv1:15, Lv2:25, Lv3:35
            for e in self.enemies:
                if e.alive:
                    if isinstance(e, Boss): e.take_damage(bomb_dmg)
                    else:
                        e.alive=False
                        self.ps.emit(e.x,e.y,20,[NEON_ORANGE,NEON_RED,WHITE,NEON_YELLOW])
                        self.ps.emit(e.x,e.y,8,WHITE,speed_range=(3,8),life_range=(10,25),size=3)
                        if len(self.shockwaves)<Game.MAX_SHOCKWAVES:
                            self.shockwaves.append(Shockwave(e.x,e.y,60,NEON_ORANGE,4,0))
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
            # 四级质变: 突纩弹幕风暴
            if getattr(self.player, '_mut4_ultimate', False):
                bullet_count = 150
                spread_deg = 24
                base_dmg = self.player.atk
            elif getattr(self.player, '_mut3_ultimate', False):
                bullet_count = 120
                spread_deg = 36
                base_dmg = max(3, self.player.atk // 2)
            elif self.player.fighter_type == 5 and self.player.mutation >= 3:
                bullet_count = 90
                spread_deg = 36
            elif self.player.mutation >= 3:
                bullet_count = 60
                spread_deg = 90
            else:
                bullet_count = 30
                spread_deg = 90
            for i in range(bullet_count):
                ang_deg = -spread_deg/2 + i * (spread_deg / max(1, bullet_count - 1))
                ang = math.radians(ang_deg)
                spd = 10
                lb = Bullet(self.player.x, self.player.y - 15, math.sin(ang)*spd, -math.cos(ang)*spd, bc, 6, base_dmg, True)
                self.pb.append(lb)
        elif sk=='a_dash':
            # 暗影冲刺: 移速x5
            lv = self.player.active_skills.get('a_dash', 1)
            duration = (120 + (lv - 1) * 60)  # Lv1:2s, Lv2:3s, Lv3:4s
            _orig_spd = self.player.speed
            # 四级质变: 突纩暗影冲刺
            if getattr(self.player, '_mut4_ultimate', False):
                duration = 600  # 10秒
                self.player.speed = self.player.speed * 10
                self.player.atk += 10
            elif getattr(self.player, '_mut3_ultimate', False):
                duration = 480  # 8秒
                self.player.speed = self.player.speed * 8
                self.player._dash_instant_kill = True  # 碰到非BOSS秒杀
            else:
                self.player.speed = self.player.speed * 5
            self.player.dash_timer = duration
            self.player.dash_orig_speed = _orig_spd
            self.player.invincible = duration
            self.player._dash_hit_set = set()
        # magnet removed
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
            # 四级质变: 突纩冰冻领域
            if getattr(self.player, '_mut4_ultimate', False):
                freeze_dur = 900  # 15秒
                for e in self.enemies:
                    if e.alive and not isinstance(e, Boss):
                        e.take_damage(self.player.atk * 2)
            elif getattr(self.player, '_mut3_ultimate', False):
                freeze_dur = 720  # 12秒
                for e in self.enemies:
                    if e.alive and not isinstance(e, Boss):
                        e.take_damage(self.player.atk)
            for e in self.enemies:
                if e.alive:
                    e.freeze_timer=max(getattr(e,'freeze_timer',0),freeze_dur)
                    # Ice freeze zone adds 10-second stun
                    e.stun_timer = max(getattr(e, 'stun_timer', 0), 600)
            self.ps.emit(self.player.x,self.player.y,30,(100,200,255),speed_range=(2,6),life_range=(30,60))
            self.floating.append(FloatingText(self.player.x,self.player.y-30,'冰冻领域',(100,200,255),24,60))
        # ---- meteor: story mode from base upward, duel mode from player radial ----
        elif sk=='a_meteor':
            lv = self.player.active_skills.get(sk, 1)
            count = 20 + (lv - 1) * 10
            meteor_dmg = 2
            if getattr(self.player, '_mut4_ultimate', False):
                count = 100; meteor_dmg = self.player.atk
            elif getattr(self.player, '_mut3_ultimate', False):
                count = 80; meteor_dmg = max(5, self.player.atk // 2)
            if self.duel_mode:
                ox, oy = self.player.x, self.player.y
                for i in range(count):
                    ang = random.uniform(0, 2 * math.pi)
                    spd = random.uniform(3, 6)
                    vx = math.cos(ang) * spd; vy = math.sin(ang) * spd - 2
                    b = Bullet(ox, oy, vx, vy, NEON_RED, 20, meteor_dmg, True)
                    b.pierce = True; b.pierce_count = 1; b.meteor = True
                    self.pb.append(b)
            else:
                for i in range(count):
                    x = random.randint(0, WIDTH)
                    b = Bullet(x, HEIGHT, 0, -random.uniform(4, 7), NEON_RED, 20, meteor_dmg, True)
                    b.pierce = True; b.pierce_count = 1; b.meteor = True
                    self.pb.append(b)
        # ---- 龙卷风: Lv1 every 20px CD20s, Lv2 every 15px CD20s, Lv3 every 15px CD15s ----
        # ---- tornado: story mode wall from bottom, duel mode from player ----
        elif sk=='a_tornado':
            lv = self.player.active_skills.get(sk, 1)
            tornado_kb = {1:10, 2:25, 3:50}.get(lv, 10)
            tornado_dmg = self.player.atk + 50
            if getattr(self.player, '_mut4_ultimate', False):
                tornado_kb = 100; tornado_dmg = self.player.atk * 3
            elif getattr(self.player, '_mut3_ultimate', False):
                tornado_kb = 80; tornado_dmg = self.player.atk * 2
            if self.duel_mode:
                tornado_count = {1:5, 2:7, 3:10}.get(lv, 5)
                ox, oy = self.player.x, self.player.y
                for i in range(tornado_count):
                    ang = random.uniform(-0.5, 0.5)
                    spd = random.uniform(5, 8)
                    vx = math.sin(ang) * spd; vy = -math.cos(ang) * spd
                    b = Bullet(ox + random.randint(-10,10), oy, vx, vy, NEON_GREEN, 9, 1, True)
                    b.knockback = 1; b.knockback_px = tornado_kb
                    b.pierce = True; b.pierce_count = 9999
                    self.pb.append(b)
            else:
                spacing = 1 if lv >= 2 else 15
                for x in range(0, WIDTH, spacing):
                    b = Bullet(x, HEIGHT, 0, -8, NEON_GREEN, 9, tornado_dmg, True)
                    b.knockback = 1; b.knockback_px = tornado_kb
                    b.pierce = True; b.pierce_count = 9999
                    self.pb.append(b)
        elif sk=='a_holy_baptism':
            lv = self.player.active_skills.get(sk, 1)
            repeat_count = lv * 3
            holy_dmg = 1
            # 四级质变: 突纩圣光洗礼
            if getattr(self.player, '_mut4_ultimate', False):
                repeat_count = 20
                holy_dmg = self.player.atk
            elif getattr(self.player, '_mut3_ultimate', False):
                repeat_count = 15
                holy_dmg = max(5, self.player.atk // 2)
            for _ in range(repeat_count):
                for e in self.enemies:
                    if not e.alive: continue
                    e.take_damage(holy_dmg)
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
            # 四级质变: 突纩暗影吸血
            if getattr(self.player, '_mut4_ultimate', False):
                dmg = self.player.atk * 2
                self.player.invincible = max(self.player.invincible, 300)  # 5秒无敌
            elif getattr(self.player, '_mut3_ultimate', False):
                dmg = self.player.atk
                self.player.invincible = max(self.player.invincible, 180)  # 3秒无敌
            for e in self.enemies:
                if e.alive:
                    e.take_damage(dmg);total_dmg+=dmg
                    self.ps.emit(e.x,e.y,8,NEON_RED,speed_range=(2,4),life_range=(15,30))
            heal_mult = 3 if getattr(self.player, '_mut3_ultimate', False) else 1
            self.player.hp=min(self.player.max_hp,self.player.hp+total_dmg*heal_mult)
            self.ps.emit(self.player.x,self.player.y,20,NEON_RED,speed_range=(2,6),life_range=(20,50))
        # ---- 机甲风暴: spawn drones that shoot 3 bullets/sec each ----
        elif sk=='a_mech_storm':
            lv = self.player.active_skills.get(sk, 1)
            drone_count = 4 + (lv - 1) * 2
            drone_hp = 3
            drone_radius = 60
            drone_timer = 600
            # 四级质变: 突纩机甲风暴
            if getattr(self.player, '_mut4_ultimate', False):
                drone_count = 20
                drone_hp = 10
                drone_radius = 90
                drone_timer = 1200
            elif getattr(self.player, '_mut3_ultimate', False):
                drone_count = 16
                drone_hp = 8
                drone_radius = 80
                drone_timer = 900
            self.drones = []
            for i in range(drone_count):
                angle = i * (2 * math.pi / drone_count)
                self.drones.append({
                    'angle': angle,
                    'hp': drone_hp,
                    'max_hp': drone_hp,
                    'radius': drone_radius,
                    'shoot_cd': 0,
                    'timer': drone_timer, 'max_timer': drone_timer,
                    'x': 0, 'y': 0,
                })
        # ---- 影分身术: 6 clones that shoot in all directions ----
        elif sk=='a_shadow_clone':
            lv = self.player.active_skills.get(sk, 1)
            clone_count = [2, 4, 6][max(0, min(lv-1, 2))]
            clone_timer = 600
            # 四级质变: 突纩影分身术
            if getattr(self.player, '_mut4_ultimate', False):
                clone_count = 18
                clone_timer = 1200
                self.player.homing = min(3, self.player.homing + 2)
            elif getattr(self.player, '_mut3_ultimate', False):
                clone_count = 12
                clone_timer = 900
                self.player.homing = min(3, self.player.homing + 1)
            self.player.clone_timer = clone_timer
            self.player.clone_count = clone_count
        # ---- 电磁轨道炮: 贯穿光束 ----
        # ============ 第二章科技技能 ============
        # ============ 第三章生物技能 ============
        # ============ 第二章通用大招 ============
                # ===== Ch1 Ultimates =====
        elif sk=='u_chain_storm':
            if not self._ch_lock(sk, 1): return
            for e in self.enemies:
                if e.alive: e.take_damage(15)
            for _ in range(20): self.ps.emit(random.randint(40,WIDTH-40),random.randint(60,HEIGHT-100),5,(180,255,255))
            self.sound.play('laser'); self.trigger_shake(8, 20); self.trigger_flash((180,255,255), 8)
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'连锁风暴',(180,255,255),28,120))

        # ===== Ch2 Ultimates ===== removed

        # ===== 新增大招实现 =====
        elif sk=='u_time_stop':
            lv = self.player.active_skills.get(sk, 1)
            dur = {1:180, 2:240, 3:300}.get(lv, 180)
            cd = {1:2700, 2:2100, 3:1500}.get(lv, 2700)
            for e in self.enemies:
                if e.alive: e.freeze_timer = max(getattr(e,'freeze_timer',0), dur)
            for eb in list(self.eb):
                eb._frozen = True; eb._orig_vx = eb.vx; eb._orig_vy = eb.vy
                eb.vx = 0; eb.vy = 0
            self.player._time_stop_timer = dur
            self.player._time_stop_lv = lv
            # Lv3: damage all frozen enemies
            if lv >= 3:
                for e in self.enemies:
                    if e.alive: e.take_damage(self.player.atk * 5)
            elif lv >= 2:
                for e in self.enemies:
                    if e.alive: e.take_damage(self.player.atk * 2)
            for r in range(50, 400, 50):
                self.shockwaves.append(Shockwave(WIDTH//2, HEIGHT//2, r, (200,200,255), 3, 0))
            self.screen_flash_color = (200,200,255); self.screen_flash_timer = 30
            self.sound.play('freeze_s'); self.trigger_shake(10, 25)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'时间静止',(200,200,255),32,120))
        elif sk=='u_black_hole':
            lv = self.player.active_skills.get(sk, 1)
            dur = {1:300, 2:360, 3:420}.get(lv, 300)
            cd = {1:3600, 2:2700, 3:1800}.get(lv, 3600)
            radius = {1:300, 2:400, 3:500}.get(lv, 300)
            self.player._black_hole_timer = dur
            self.player._black_hole_x = WIDTH // 2
            self.player._black_hole_y = HEIGHT // 2
            self.player._black_hole_radius = radius
            self.player._black_hole_lv = lv
            self._bh_dmg_mult = {}  # track doubling damage per enemy
            for r in range(400, 50, -50):
                self.shockwaves.append(Shockwave(WIDTH//2, HEIGHT//2, r, (150,0,200), 4, 0))
            self.screen_flash_color = (100,0,150); self.screen_flash_timer = 20
            self.sound.play('storm_s'); self.trigger_shake(12, 30)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'黑洞吸引',(150,0,200),32,120))
        elif sk=='u_energy_absorb':
            lv = self.player.active_skills.get(sk, 1)
            heal_cap = {1:20, 2:40, 3:60}.get(lv, 20)
            cd = {1:1800, 2:1500, 3:1200}.get(lv, 1800)
            healed = 0
            for eb in list(self.eb):
                self.bullet_pool.release(eb); healed += 1
            self.eb.clear()
            heal_amt = min(healed, heal_cap)
            self.player.hp = min(self.player.max_hp, self.player.hp + heal_amt)
            if lv >= 2: self.player.invincible = max(self.player.invincible, 180)
            if lv >= 3: self.player.invincible = max(self.player.invincible, 300); self.player.atk += 3
            for r in range(300, 30, -40):
                self.shockwaves.append(Shockwave(self.player.x, self.player.y, r, (0,255,200), 3, 0))
            self.screen_flash_color = (0,255,200); self.screen_flash_timer = 15
            self.sound.play('heal_s'); self.trigger_shake(4, 10)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(self.player.x,self.player.y-40,f'+{healed}HP',(0,255,200),26,60))
        elif sk=='u_phantom_slash':
            lv = self.player.active_skills.get(sk, 1)
            mult = {1:3, 2:5, 3:8}.get(lv, 3)
            cd = {1:2700, 2:2100, 3:1500}.get(lv, 2700)
            targets = [e for e in self.enemies if e.alive]
            for e in targets:
                dmg = self.player.atk * mult
                e.take_damage(dmg)
                if lv >= 2: e.stun_timer = max(getattr(e,'stun_timer',0), 60)
                if lv >= 3: e.take_damage(self.player.atk * 3)
                self.shockwaves.append(Shockwave(e.x, e.y, 40, (200,100,255), 4, 0))
                self.player.x = e.x; self.player.y = e.y - 30
            self.player.invincible = max(self.player.invincible, 60)
            self.screen_flash_color = (200,100,255); self.screen_flash_timer = 20
            self.sound.play('slash_s'); self.trigger_shake(10, 25)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'幻影斘击',(200,100,255),32,120))
        elif sk=='u_star_fall':
            lv = self.player.active_skills.get(sk, 1)
            dur = {1:240, 2:360, 3:480}.get(lv, 240)
            cd = {1:2400, 2:1800, 3:1200}.get(lv, 2400)
            self.player._star_fall_timer = dur
            self.player._star_fall_count = 0
            self.player._star_fall_lv = lv
            self.shockwaves.append(Shockwave(WIDTH//2, 0, 400, (255,200,100), 5, 0))
            self.screen_flash_color = (255,200,100); self.screen_flash_timer = 20
            self.sound.play('explosion'); self.trigger_shake(8, 20)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'星辰坠落',(255,200,100),32,120))
        elif sk=='u_sword_aura':
            lv = self.player.active_skills.get(sk, 1)
            dur = {1:480, 2:600, 3:720}.get(lv, 480)
            cd = {1:2400, 2:2100, 3:1800}.get(lv, 2400)
            blades = {1:3, 2:4, 3:5}.get(lv, 3)
            self.player._sword_aura_timer = dur
            self.player._sword_aura_lv = lv
            self.player._sword_aura_blades = blades
            for r in range(30, 150, 30):
                self.shockwaves.append(Shockwave(self.player.x, self.player.y, r, (255,255,200), 3, 0))
            self.screen_flash_color = (255,255,200); self.screen_flash_timer = 12
            self.sound.play('upgrade'); self.trigger_shake(6, 15)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(self.player.x,self.player.y-60,'剑气领域',(255,255,200),32,120))
        # ===== Hidden: Void Storm =====
        elif sk=='a_void_storm':
            lv = self.player.active_skills.get(sk, 1)
            dur = 300  # 5 seconds vortex
            cd = 1800  # 30 seconds cooldown
            self.player._void_storm_timer = dur
            self.player._void_storm_lv = lv
            for r in range(50, 500, 50):
                self.shockwaves.append(Shockwave(WIDTH//2, HEIGHT//2, r, (150,0,255), 4, 0))
            self.screen_flash_color = (150,0,255); self.screen_flash_timer = 30
            self.sound.play('storm_s'); self.trigger_shake(15, 40)
            self.player.active_cds[sk] = cd
            self.floating.append(FloatingText(WIDTH//2,HEIGHT//2-60,'\u865a\u7a7a\u98ce\u66b4',(150,50,255),36,120))

        # ============ 第三章通用大招 ============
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
        if scale <= 0: return pos  # 防止除零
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
        elif self.state==Game.SDM: self._draw_duel_menu()
        elif self.state==Game.SDS: self._draw_duel_select()
        elif self.state==Game.SDC: self._draw_duel_play(); self._draw_duel_countdown()
        elif self.state==Game.SDP: self._draw_duel_play()
        elif self.state==Game.SDD: self._draw_duel_done()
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
            h=self.fm.render('ENTER 选择模式',True,WHITE)
            self.screen.blit(h,(WIDTH//2-h.get_width()//2,380))
            h2=self.ft.render('闯关模式 / 单挑模式',True,NEON_YELLOW)
            self.screen.blit(h2,(WIDTH//2-h2.get_width()//2,410))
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
            if i == 10: continue  # Hidden character, not shown
            col=i%5;row=i//5;cx=25+col*132;cy=90+row*310;sel=(i==self.fighter_sel);bg=(30,30,60) if sel else (20,20,35)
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
        # Void Eye target indicator
        if self.player and getattr(self.player, '_void_target', None):
            _vt = self.player._void_target
            if getattr(_vt, 'alive', False):
                vx, vy = int(_vt.x), int(_vt.y)
                pulse = int(math.sin(self.mt * 0.15) * 4)
                pygame.draw.circle(self.screen, (180,50,255), (vx, vy - 24), 10 + pulse, 2)
                pygame.draw.circle(self.screen, (255,150,255), (vx, vy - 24), 5 + pulse // 2)
                _mult = getattr(self.player, '_void_dmg_mult', 1.0)
                if _mult > 1.0:
                    mt = self.ft.render(f'x{int(_mult)}', True, (180,50,255))
                    self.screen.blit(mt, (vx - mt.get_width()//2, vy - 40))
        for b in self.pb: b.draw(self.screen)
        for b in self.eb: b.draw(self.screen)
        for sw in self.shockwaves: sw.draw(self.screen)
        for h in self.weather_hazards: h.draw(self.screen)
        for vx in self.vortices:
            if hasattr(vx, "draw_debug"): vx.draw_debug(self.screen, self.ft)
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
        if self.base_obj and getattr(self.base_obj, "damage_reduce_pct", 0) > 0:
            dr=self.ft.render(f"基地减伤 {int(round(self.base_obj.damage_reduce_pct*100))}%",True,NEON_GREEN)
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
        # Super mutation status text
        if self.player.alive and getattr(self.player, 'super_mut', 0) > 0:
            _sm_names = {1: '射速超之变', 2: '弹幕超之变', 3: '伤害超之变', 4: '爆炸超之变', 5: '防御超之变',
                       6: '潜行超之变', 7: '冰霜超之变', 8: '风暴超之变', 9: '圣光超之变', 10: '机甲超之变'}
            _sm_colors = {1: (255,50,50), 2: (255,100,255), 3: (255,200,0), 4: (255,100,0), 5: (100,200,255),
                          6: (150,0,200), 7: (100,180,255), 8: (0,200,100), 9: (255,220,100), 10: (180,180,200)}
            _sm_list = getattr(self.player, '_super_muts', [])
            _sm_parts = [_sm_names.get(s, "") for s in _sm_list]
            _sm_color = _sm_colors.get(_sm_list[-1], WHITE) if _sm_list else WHITE
            _sm_txt = self.ft.render(chr(9733) + chr(9733).join(_sm_parts) + chr(9733), True, _sm_color)
            self.screen.blit(_sm_txt, (WIDTH//2 - _sm_txt.get_width()//2, 30))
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
        # 圣光超之变: 每秒回复5%HP (仅在游玩状态生效)
        if self.state == Game.SPA and self.player.alive and getattr(self.player, '_super_holy_regen', False) and self.mt % 60 == 0:
            _heal = max(1, self.player.max_hp // 20)
            self.player.hp = min(self.player.max_hp, self.player.hp + _heal)
            self.ps.emit(self.player.x, self.player.y, 5, (255,220,100))
        # 机甲超之变: 自动炮台 (仅在游玩状态生效)
        if self.state == Game.SPA and self.player.alive and getattr(self.player, '_super_auto_turret', False) and self.mt % 15 == 0:
            for _t_e in self.enemies:
                if _t_e.alive:
                    _tdx = _t_e.x - self.player.x; _tdy = _t_e.y - self.player.y
                    _td = math.hypot(_tdx, _tdy)
                    if _td > 0 and _td < 400:
                        _tvx = _tdx/_td*6; _tvy = _tdy/_td*6
                        _tb = Bullet(self.player.x, self.player.y, _tvx, _tvy, (180,180,200), 6, max(1, self.player.atk//2), True)
                        if len(self.pb) < Game.MAX_BULLETS: self.pb.append(_tb)
                        break
        # Super mutation aura glow
        if self.player.alive and getattr(self.player, 'super_mut', 0) > 0:
            _sm = self.player.super_mut
            _sm_colors = {1:(255,50,50),2:(255,100,255),3:(255,200,0),4:(255,100,0),5:(100,200,255),
                          6:(150,0,200),7:(100,180,255),8:(0,200,100),9:(255,220,100),10:(180,180,200)}
            _sm_c = _sm_colors.get(_sm, (255,255,255))
            _pulse = int(abs(math.sin(self.mt * 0.06)) * 20) + 8
            _aura_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(_aura_surf, (_sm_c[0], _sm_c[1], _sm_c[2], _pulse), (0, 0, WIDTH, HEIGHT), 3)
            self.screen.blit(_aura_surf, (0, 0))
            # 环绕玩害的光圈粒子
            if self.mt % 6 == 0:
                _ang = random.uniform(0, 6.283)
                _dist = random.uniform(20, 35)
                _ex = self.player.x + math.cos(_ang) * _dist
                _ey = self.player.y + math.sin(_ang) * _dist
                self.ps.emit(_ex, _ey, 2, [_sm_c], speed_range=(0,1), life_range=(10,20), size=2)
    def _draw_active_skills(self):
        if not self.player: return
        skills=[(k,v) for k,v in self.player.active_skills.items() if v>0 and k!='mutation']
        if not skills: return
        bw=50;gap=5;total=len(skills)*(bw+gap)-gap
        sx=WIDTH//2-total//2;sy=HEIGHT-65
        icons={'a_shield':'盾','a_bomb':'爆','a_slow':'缓',
               'a_beam':'激','a_dash':'闪','a_drone':'僚',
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
               'u_time_stop':'时','u_black_hole':'洞','u_energy_absorb':'吸',
               'u_phantom_slash':'斩','u_star_fall':'星','u_sword_aura':'剑',
               'a_void_storm':'虚',
               'mutation':'变','mutation_1':'变','mutation_2':'变','mutation_3':'变','mutation_4':'变',
               'super_mut':'超',
                'combo_time_hole':'洞','combo_orbital_fusion':'聚','combo_overclock_plasma':'炮',
                'combo_emp_storm':'暗','combo_eternal_barrier':'垒','combo_abyss_rage':'暴',
                'combo_toxic_apocalypse':'毒','combo_star_sword':'星',
                'combo_ice_laser':'冰','combo_meteor_bomb':'炸','combo_holy_tornado':'旋'}
        # 使用缓存字体避免每帧创建
        font_18 = FloatingText._get_font(18)
        for i,(sk,lv) in enumerate(skills):
            bx=sx+i*(bw+gap);cd=self.player.active_cds.get(sk,0)
            bg=DARK_GRAY if cd>0 else NEON_BLUE
            # Combo skills get a pulsing glow
            if sk.startswith("combo_"):
                _pulse = int(abs(math.sin(self.mt * 0.05)) * 100)
                _combo_color = (min(255, 100+_pulse), min(255, 50+_pulse), 255)
                pygame.draw.rect(self.screen, _combo_color, (bx-2, sy-2, bw+4, bw+4), border_radius=7)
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

    # ========== DUEL MODE ==========
    def _start_duel(self):
        """Start a duel round"""
        ft_p = FIGHTERS[self.duel_sel]
        ft_a = FIGHTERS[self.duel_ai_sel]
        # Save old player state before reset
        _old_p = self.player
        # Create player
        self.player = Player()
        self.player.hp = 1; self.player.max_hp = 1
        self.player.speed = ft_p['speed']; self.player.shoot_cd_max = 60  # 1 bullet/sec
        self.player.atk = 1
        self.player.fighter_type = self.duel_sel
        self.player.fighter_color_map = ft_p['color_map']
        self.player.fighter_ship = ft_p['ship']
        self.player.fighter_bullet_color = ft_p['bullet_color']
        if ft_p.get('pierce'): self.player.pierce = ft_p['pierce']
        if ft_p.get('freeze'): self.player.freeze = ft_p['freeze']
        if ft_p.get('big_bomb'): self.player.big_bomb = ft_p['big_bomb']
        if ft_p.get('homing'): self.player.homing = ft_p['homing']
        if ft_p.get('vampire'): self.player.vampire = ft_p['vampire']
        if ft_p.get('bounce'): self.player.bounce = ft_p['bounce']
        if ft_p.get('regen_speed'): self.player.regen_speed = ft_p['regen_speed']
        if ft_p.get('regen_amount'): self.player.regen_amount = ft_p['regen_amount']
        if ft_p.get('void_eye'): self.player.void_eye = ft_p['void_eye']
        self.player.x = WIDTH // 4; self.player.y = HEIGHT // 2
        self.player.active_skills = dict(ft_p.get('active', {}))
        self.player.active_cds = {k: 0 for k in self.player.active_skills}
        # Re-apply accumulated player upgrades from previous rounds
        if _old_p and self._player_upgrades:
            try: _restore_player_upgrades(self.player, _old_p, self._player_upgrades)
            except Exception: pass
        # Create AI opponent
        self.duel_ai = Player()
        self.duel_ai.hp = 1; self.duel_ai.max_hp = 1
        self.duel_ai.speed = ft_a['speed']; self.duel_ai.shoot_cd_max = 60  # 1 bullet/sec
        self.duel_ai.atk = 1
        self.duel_ai.fighter_type = self.duel_ai_sel
        self.duel_ai.fighter_color_map = ft_a['color_map']
        self.duel_ai.fighter_ship = ft_a['ship']
        self.duel_ai.fighter_bullet_color = ft_a['bullet_color']
        if ft_a.get('pierce'): self.duel_ai.pierce = ft_a['pierce']
        if ft_a.get('freeze'): self.duel_ai.freeze = ft_a['freeze']
        if ft_a.get('big_bomb'): self.duel_ai.big_bomb = ft_a['big_bomb']
        if ft_a.get('homing'): self.duel_ai.homing = ft_a['homing']
        if ft_a.get('vampire'): self.duel_ai.vampire = ft_a['vampire']
        if ft_a.get('bounce'): self.duel_ai.bounce = ft_a['bounce']
        self.duel_ai.x = WIDTH * 3 // 4; self.duel_ai.y = HEIGHT // 2
        self.duel_ai.active_skills = dict(ft_a.get('active', {}))
        self.duel_ai.active_cds = {k: 0 for k in self.duel_ai.active_skills}
        self.duel_ai.alive = True; self.duel_ai.invincible = 60
        # Re-apply accumulated AI upgrades
        for _upick in self._ai_upgrades:
            _reapply_ai_upgrade(self.duel_ai, _upick, self.duel_ai_sel)
        # Player upgrades are applied via _apply_upgrade (upgrade screen)
        for _b in self.pb: self.bullet_pool.release(_b)
        for _b in self.eb: self.bullet_pool.release(_b)
        self.enemies = []; self.pb = []; self.eb = []; self.ps.particles = []
        self.duel_rounds += 1
        self.upgrade_counts = {}
        self.duel_countdown = 180  # 3s at 60fps
        self.state = Game.SDC

    def _update_duel(self):
        """Update duel mode gameplay"""
        if not self.player or not self.duel_ai: return
        # Player input
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: dx = -1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx = 1
        if keys[pygame.K_UP] or keys[pygame.K_w]: dy = -1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]: dy = 1
        if dx != 0 and dy != 0: dx *= 0.7071; dy *= 0.7071
        self.player.x += dx * self.player.speed; self.player.y += dy * self.player.speed
        self.player.x = max(12, min(WIDTH - 12, self.player.x))
        self.player.y = max(60, min(HEIGHT - 40, self.player.y))
        if self.player.shoot_cd > 0: self.player.shoot_cd -= 1
        # Player shooting (SPACE to fire, like story mode)
        if keys[pygame.K_SPACE]:
            self._do_shooting()
        # AI logic
        if self.duel_ai.alive:
            import random as _rnd
            # AI movement - dodge player bullets and approach player (smoothed)
            ai_dx, ai_dy = 0, 0
            if not hasattr(self.duel_ai, '_dodge_timer'): self.duel_ai._dodge_timer = 0
            if not hasattr(self.duel_ai, '_dodge_dir'): self.duel_ai._dodge_dir = 0
            if not hasattr(self.duel_ai, '_move_smooth_x'): self.duel_ai._move_smooth_x = 0.0
            if not hasattr(self.duel_ai, '_move_smooth_y'): self.duel_ai._move_smooth_y = 0.0
            if self.duel_ai._dodge_timer > 0:
                self.duel_ai._dodge_timer -= 1
                ai_dx = self.duel_ai._dodge_dir
            else:
                # Dodge nearest player bullet
                nearest_bullet = None; nb_dist = 200
                for b in self.pb:
                    if not b.alive: continue
                    d = math.hypot(b.x - self.duel_ai.x, b.y - self.duel_ai.y)
                    if d < nb_dist: nb_dist = d; nearest_bullet = b
                if nearest_bullet and nb_dist < 120:
                    # Dodge perpendicular to bullet direction
                    if nearest_bullet.vx != 0:
                        self.duel_ai._dodge_dir = 1 if nearest_bullet.vx > 0 else -1
                    else:
                        self.duel_ai._dodge_dir = _rnd.choice([-1, 1])
                    self.duel_ai._dodge_timer = 15  # commit to dodge for 15 frames
                    ai_dx = self.duel_ai._dodge_dir
                else:
                    # Move toward player (with wider dead zone to reduce jitter)
                    if self.duel_ai.x < self.player.x - 60: ai_dx = 1
                    elif self.duel_ai.x > self.player.x + 60: ai_dx = -1
                    # Vertical positioning
                    if self.duel_ai.y > self.player.y + 70: ai_dy = -1
                    elif self.duel_ai.y < self.player.y - 70: ai_dy = 1
            # Smooth movement blending (0.3 new + 0.7 old) to prevent jitter
            self.duel_ai._move_smooth_x = self.duel_ai._move_smooth_x * 0.7 + ai_dx * 0.3
            self.duel_ai._move_smooth_y = self.duel_ai._move_smooth_y * 0.7 + ai_dy * 0.3
            _sdx = self.duel_ai._move_smooth_x
            _sdy = self.duel_ai._move_smooth_y
            # Only move if smoothed value is significant
            if abs(_sdx) < 0.05: _sdx = 0
            if abs(_sdy) < 0.05: _sdy = 0
            self.duel_ai.x += _sdx * self.duel_ai.speed * 0.8
            self.duel_ai.y += _sdy * self.duel_ai.speed * 0.6
            self.duel_ai.x = max(12, min(WIDTH - 12, self.duel_ai.x))
            self.duel_ai.y = max(60, min(HEIGHT - 40, self.duel_ai.y))
            # AI shooting
            if self.duel_ai.shoot_cd > 0: self.duel_ai.shoot_cd -= 1
            if self.duel_ai.shoot_cd <= 0:
                self.duel_ai.shoot_cd = max(1, self.duel_ai.shoot_cd_max)
                bc = getattr(self.duel_ai, 'fighter_bullet_color', NEON_RED)
                aim_dx = self.player.x - self.duel_ai.x; aim_dy = self.player.y - self.duel_ai.y
                aim_d = math.hypot(aim_dx, aim_dy)
                if aim_d > 0:
                    spd = 6
                    b = Bullet(self.duel_ai.x, self.duel_ai.y + 15, aim_dx/aim_d*spd, aim_dy/aim_d*spd, bc, 9, self.duel_ai.atk, False)
                else:
                    b = Bullet(self.duel_ai.x, self.duel_ai.y + 15, 0, 6, bc, 9, self.duel_ai.atk, False)
                if self.duel_ai.pierce > 0: b.pierce = True; b.pierce_count = 9999
                if self.duel_ai.homing > 0: b.homing = self.duel_ai.homing
                self.eb.append(b)
                # AI skill usage - strategic with slight randomness
                if self.duel_ai.active_skills:
                    _ai = self.duel_ai
                    _dist = math.hypot(self.player.x - _ai.x, self.player.y - _ai.y)
                    _hp_ratio = _ai.hp / max(1, _ai.max_hp)
                    _x_aligned = abs(self.player.x - _ai.x) < 80
                    # Build candidate skills with priority scores
                    _candidates = []
                    for sk, lv in list(_ai.active_skills.items()):
                        if lv <= 0 or sk == 'mutation': continue
                        if _ai.active_cds.get(sk, 0) > 0: continue
                        _pri = 0
                        # Offensive: close range, prefer aligned targets
                        if sk in ('a_bomb', 'a_meteor'):
                            if _dist < 200: _pri = 80 + (200 - _dist) * 0.2
                            elif _dist < 350: _pri = 30
                        elif sk == 'a_beam':
                            if _dist < 180 and _x_aligned: _pri = 85
                            elif _dist < 250: _pri = 25
                        elif sk == 'a_freeze_zone':
                            if _dist < 220: _pri = 75 + (220 - _dist) * 0.15
                        elif sk == 'a_tornado':
                            if _dist < 300: _pri = 70
                        elif sk == 'a_barrage':
                            if _dist < 350: _pri = 60 + (350 - _dist) * 0.1
                        # Defensive: HP-based urgency
                        elif sk in ('a_shield', 'a_heal'):
                            if _hp_ratio < 0.3: _pri = 95
                            elif _hp_ratio < 0.5: _pri = 70
                            elif _hp_ratio < 0.7 and random.random() < 0.3: _pri = 40
                        # Dash: gap close
                        elif sk == 'a_dash':
                            if _dist > 250: _pri = 50
                            elif _dist < 150: _pri = 35
                        # Holy: heal + invincible when hurt
                        elif sk == 'a_holy_baptism':
                            if _hp_ratio < 0.5: _pri = 85
                            elif _hp_ratio < 0.8: _pri = 40
                        # Shadow drain: close range lifesteal
                        elif sk == 'a_shadow_drain':
                            if _dist < 180: _pri = 80
                            elif _dist < 280: _pri = 40
                        # Mech storm: summon drones when in range
                        elif sk == 'a_mech_storm':
                            if _dist < 300: _pri = 65
                        # Shadow clone: burst damage at range
                        elif sk == 'a_shadow_clone':
                            if _dist < 350: _pri = 60
                        # Railgun: big single target hit
                    # Pick highest priority skill, add randomness to decision
                    if _candidates:
                        _candidates.sort(key=lambda x: -x[1])
                        _sk, _pri = _candidates[0]
                        # Higher priority = more likely to fire, with random jitter
                        _chance = min(0.35, _pri / 500.0 + random.uniform(0, 0.05))
                        if random.random() < _chance:
                            self._ai_activate(_sk)
        # Update bullets
        for b in self.pb: b.update([self.duel_ai] if self.duel_ai.alive else [])  # track AI
        for b in self.eb: b.update([self.player] if self.player.alive else [])  # track player
        _dead_pb = [b for b in self.pb if not b.alive]
        self.pb = [b for b in self.pb if b.alive]
        for _b in _dead_pb: self.bullet_pool.release(_b)
        _dead_eb = [b for b in self.eb if not b.alive]
        self.eb = [b for b in self.eb if b.alive]
        for _b in _dead_eb: self.bullet_pool.release(_b)
        # Player bullets hit AI
        for b in self.pb[:]:
            if not b.alive or not self.duel_ai.alive: continue
            if abs(b.x - self.duel_ai.x) < 15 and abs(b.y - self.duel_ai.y) < 15:
                self.duel_ai.hp -= b.damage
                self.ps.emit(self.duel_ai.x, self.duel_ai.y, 8, NEON_ORANGE)
                b.alive = False
                if self.duel_ai.hp <= 0:
                    self.duel_ai.alive = False
                    self.duel_winner = 'player'
                    self.state = Game.SDD
                    self.duel_wins += 1
                    self.duel_upgrade_pending = True
                    self.sound.play('explosion')
                    self.trigger_shake(8, 15)
        # AI bullets hit player
        for b in self.eb[:]:
            if not b.alive or not self.player.alive: continue
            if abs(b.x - self.player.x) < 15 and abs(b.y - self.player.y) < 15:
                self.player.hp -= b.damage
                self.ps.emit(self.player.x, self.player.y, 8, NEON_RED)
                b.alive = False
                if self.player.hp <= 0:
                    self.player.alive = False
                    self.duel_winner = 'ai'
                    self.state = Game.SDD
                    self.duel_losses += 1
                    self.duel_upgrade_pending = True
                    self.sound.play('hurt')
                    self.trigger_shake(8, 15)
        # Regen
        if self.player.alive and self.player.regen_amount > 0:
            self.player.regen_timer += 1
            if self.player.regen_timer >= max(30, 300 - (self.player.regen_speed - 1) * 30):
                self.player.regen_timer = 0
                self.player.hp = min(self.player.max_hp, self.player.hp + self.player.regen_amount)
        if self.duel_ai.alive and self.duel_ai.regen_amount > 0:
            self.duel_ai.regen_timer += 1
            if self.duel_ai.regen_timer >= max(30, 300 - (self.duel_ai.regen_speed - 1) * 30):
                self.duel_ai.regen_timer = 0
                self.duel_ai.hp = min(self.duel_ai.max_hp, self.duel_ai.hp + self.duel_ai.regen_amount)
        self.ps.update()
        self.mt += 1

    def _duel_next_round(self):
        if self.duel_winner == 'ai':
            # Player lost: player chooses upgrade
            self._gen_upgrades()
            self.state = Game.SUP
        elif self.duel_winner == 'player':
            # AI lost: AI gets random upgrade from full pool
            self._apply_ai_upgrade()
            self._start_duel()
        else:
            # Draw: both get nothing
            self._start_duel()

    def _ai_activate(self, sk):
        "AI uses a skill in duel mode"
        ai = self.duel_ai
        if ai.active_cds.get(sk, 0) > 0: return
        lv = ai.active_skills.get(sk, 1)
        cd_map = {'a_shield':600,'a_bomb':900,'a_beam':480,'a_heal':360,
                  'a_freeze_zone':720,'a_meteor':900,'a_tornado':600,
                  'a_dash':240,'a_drone':600,
                  'a_barrage':600,'a_slow':720,
                  'a_holy_baptism':900,'a_shadow_drain':480,'a_mech_storm':900,
                  'a_shadow_clone':720,'a_railgun':600,'a_emp_pulse':600}
        ai.active_cds[sk] = cd_map.get(sk, 900)
        ox, oy = int(ai.x), int(ai.y)
        if sk == 'a_shield':
            ai.invincible = max(getattr(ai,'invincible',0), 300 + (lv-1)*300)
            self.ps.emit(ox, oy, 15, NEON_CYAN)
        elif sk == 'a_bomb':
            bomb_dmg = 15 + (lv-1)*10
            if self.player and self.player.alive:
                self.player.take_damage(bomb_dmg)
                self.ps.emit(self.player.x, self.player.y, 20, [NEON_ORANGE,NEON_RED,WHITE])
            self.sound.play('explosion'); self.trigger_shake(5, 10)
        elif sk == 'a_beam':
            beam_dmg = 10 + (lv-1)*5
            if self.player and self.player.alive and abs(self.player.x - ox) < 60 and self.player.y < oy:
                self.player.take_damage(beam_dmg)
                self.ps.emit(self.player.x, self.player.y, 10, NEON_CYAN)
        elif sk == 'a_heal':
            ai.hp = min(ai.max_hp, ai.hp + 2 + lv)
            self.ps.emit(ox, oy, 10, NEON_GREEN)
        elif sk == 'a_freeze_zone':
            if self.player and self.player.alive:
                self.player.slow_mult = 0.3; self.player.slow_timer = 300
                self.ps.emit(self.player.x, self.player.y, 15, (100,180,255))
        elif sk == 'a_meteor':
            count = 20 + (lv-1)*10
            for _ in range(count):
                if len(self.eb) >= Game.MAX_BULLETS: break
                ang = random.uniform(0, 2*math.pi)
                spd = random.uniform(3, 6)
                vx = math.cos(ang)*spd; vy = math.sin(ang)*spd + 2
                b = Bullet(ox, oy, vx, vy, NEON_RED, 20, 2, False)
                b.pierce = True; b.pierce_count = 1
                self.eb.append(b)
            self.sound.play('explosion')
        elif sk == 'a_tornado':
            tornado_kb = {1:10, 2:25, 3:50}.get(lv, 10)
            tornado_count = {1:5, 2:7, 3:10}.get(lv, 5)
            for _ in range(tornado_count):
                if len(self.eb) >= Game.MAX_BULLETS: break
                ang = random.uniform(-0.4, 0.4)
                spd = random.uniform(5, 8)
                vx = math.sin(ang)*spd; vy = math.cos(ang)*spd
                b = Bullet(ox+random.randint(-10,10), oy, vx, vy, NEON_GREEN, 9, 1, False)
                b.knockback = 1; b.knockback_px = tornado_kb
                b.pierce = True; b.pierce_count = 9999
                self.eb.append(b)
        elif sk == 'a_barrage':
            for _ in range(30):
                if len(self.eb) >= Game.MAX_BULLETS: break
                ang = random.uniform(-1.2, 1.2)
                spd = random.uniform(4, 7)
                vx = math.sin(ang)*spd; vy = math.cos(ang)*spd
                b = Bullet(ox, oy, vx, vy, NEON_RED, 6, 1+lv, False)
                self.eb.append(b)
        elif sk == 'a_slow':
            if self.player and self.player.alive:
                self.player.slow_mult = 0.3; self.player.slow_timer = 300
        elif sk == 'a_dash':
            ai.invincible = max(getattr(ai,'invincible',0), 60)
            if self.player and self.player.alive:
                dx = self.player.x - ai.x
                ai.x += dx * 0.4
                ai.x = max(12, min(WIDTH - 12, ai.x))
        elif sk == 'a_holy_baptism':
            heal_amt = 3 + lv * 2
            ai.hp = min(ai.max_hp, ai.hp + heal_amt)
            ai.invincible = max(getattr(ai,'invincible',0), 120)
            self.ps.emit(ox, oy, 20, (255,255,100))
        elif sk == 'a_shadow_drain':
            drain_dmg = 5 + lv * 3
            if self.player and self.player.alive:
                self.player.take_damage(drain_dmg)
                ai.hp = min(ai.max_hp, ai.hp + drain_dmg // 2)
                self.ps.emit(self.player.x, self.player.y, 15, NEON_PINK)
        elif sk == 'a_mech_storm':
            drone_count = 4 + (lv - 1) * 2
            for _di in range(drone_count):
                if len(self.eb) >= Game.MAX_BULLETS: break
                ang = _di * (360 / drone_count)
                rad = math.radians(ang)
                dx = math.cos(rad) * 60
                dy = math.sin(rad) * 60
                b = Bullet(ox + dx, oy + dy, math.cos(rad) * 4, math.sin(rad) * 4, (180,200,255), 8, max(2, ai.atk // 2), False)
                self.eb.append(b)
            self.ps.emit(ox, oy, 15, (180,200,255))
        elif sk == 'a_shadow_clone':
            clone_count = 3 + lv
            for _ci in range(clone_count):
                if len(self.eb) >= Game.MAX_BULLETS: break
                cx = ox + random.randint(-60, 60)
                cy = oy + random.randint(-30, 30)
                for _ in range(5):
                    ang = random.uniform(-0.8, 0.8)
                    spd = random.uniform(3, 6)
                    b = Bullet(cx, cy, math.sin(ang)*spd, math.cos(ang)*spd, (200,100,255), 6, max(1, ai.atk // 2), False)
                    self.eb.append(b)
            self.ps.emit(ox, oy, 15, (200,100,255))
    def _apply_ai_upgrade(self):
        """Give AI a random upgrade from the full pool"""
        ai = self.duel_ai
        ft = FIGHTERS[self.duel_ai_sel]
        # Build weighted pool of possible upgrades
        pool = []
        # === BASIC UPGRADES (weight 3 each) ===
        pool += [('atk',)] * 3
        pool += [('hp',)] * 3
        pool += [('speed',)] * 2
        pool += [('pierce',)] * 2
        pool += [('homing',)] * 2
        pool += [('freeze',)] * 1
        pool += [('knockback',)] * 1
        pool += [('vampire',)] * 1
        pool += [('stun',)] * 1
        pool += [('bounce',)] * 1
        pool += [('big_bomb',)] * 1
        pool += [('shield_shot',)] * 1
        # === MUTATIONS (weight 2 each, progressive) ===
        ai_mut = getattr(ai, 'mutation', 0)
        if ai_mut < 1: pool += [('mutation_1',)] * 2
        if ai_mut >= 1 and ai_mut < 2: pool += [('mutation_2',)] * 2
        if ai_mut >= 2 and ai_mut < 3: pool += [('mutation_3',)] * 1
        if ai_mut >= 3 and ai_mut < 4: pool += [('mutation_4',)] * 1
        # === SUPER MUTATION (weight 1, rare) ===
        # Allow multiple super mutations for AI too
        pool += [('super_mut',)] * 1
        # === ACTIVE SKILLS / ULTIMATES (weight 2) ===
        pool += [('active_skill',)] * 2
        # Pick random upgrade
        import random as _r
        pick = _r.choice(pool)[0]
        self._ai_upgrades.append(pick)
        upgrade_name = ''
        if pick == 'atk':
            ai.atk += max(1, ai.atk // 2)
            upgrade_name = '攻击力'
        elif pick == 'hp':
            ai.max_hp += 2; ai.hp = ai.max_hp
            upgrade_name = '血量'
        elif pick == 'speed':
            ai.speed += 0.5
            upgrade_name = '速度'
        elif pick == 'pierce':
            ai.pierce = min(4, ai.pierce + 1)
            upgrade_name = '穿透'
        elif pick == 'homing':
            ai.homing = min(3, ai.homing + 1)
            upgrade_name = '追踪'
        elif pick == 'freeze':
            ai.freeze = min(3, ai.freeze + 1)
            upgrade_name = '冰冻'
        elif pick == 'knockback':
            ai.knockback = min(3, ai.knockback + 1)
            upgrade_name = '击退'
        elif pick == 'vampire':
            ai.vampire = min(3, ai.vampire + 1)
            upgrade_name = '吸血'
        elif pick == 'stun':
            ai.stun = min(3, ai.stun + 1)
            upgrade_name = '眩晕'
        elif pick == 'bounce':
            ai.bounce = min(3, ai.bounce + 1)
            upgrade_name = '弹射'
        elif pick == 'big_bomb':
            ai.big_bomb = min(3, ai.big_bomb + 1)
            upgrade_name = '爆炸'
        elif pick == 'shield_shot':
            ai.shield_shot = min(3, getattr(ai, 'shield_shot', 0) + 1)
            upgrade_name = '弹幕'
        elif pick == 'mutation_1':
            ai.mutation = 1
            ft_id = ai.fighter_type
            if ft_id == 0: ai._mut1_chain_lightning = 3; ai.atk += 1
            elif ft_id == 1: ai.pierce = 4; ai._mut1_infinite_pierce = True
            elif ft_id == 2: ai._mut1_reflect = 0.5; ai.damage_reduce_pct = min(0.99, ai.damage_reduce_pct + 0.10)
            elif ft_id == 3: ai._mut1_ice_trail = True; ai.freeze = max(ai.freeze, 1)
            elif ft_id == 4: ai._mut1_fire_zone = True; ai.atk += 2
            elif ft_id == 5: ai._mut1_split = True; ai.atk += 1
            elif ft_id == 6: ai._mut1_heal_hit = 1; ai.regen_speed += 2
            elif ft_id == 7: ai._mut1_aoe_hit = 1; ai.vampire = min(3, ai.vampire + 1)
            elif ft_id == 8: ai._mut1_auto_missile = True; ai.atk += 1
            elif ft_id == 9: ai.bounce = 3; ai._mut1_bounce_dmg = True
            upgrade_name = '质变I'
        elif pick == 'mutation_2':
            ai.mutation = 2
            ai.atk *= 3; ai.atk_speed += 2
            upgrade_name = '质变II'
        elif pick == 'mutation_3':
            ai.mutation = 3
            ai.atk *= 2; ai.max_hp *= 2; ai.hp = ai.max_hp
            upgrade_name = '质变III'
        elif pick == 'mutation_4':
            ai.mutation = 4
            ai.atk *= 5; ai.max_hp *= 3; ai.hp = ai.max_hp; ai.speed += 2
            upgrade_name = '质变IV'
        elif pick == 'super_mut':
            # Random super mutation
            sm_choices = [1, 2, 3, 4, 5]
            sm_id = _r.choice(sm_choices)
            ai.super_mut = sm_id
            self._ai_upgrades[-1] = f'super_mut_{sm_id}'  # save specific type
            if sm_id == 1:  # Firerate
                ai.shoot_cd_max = 1
                upgrade_name = '射速超之变'
            elif sm_id == 2:  # Barrage
                ai.shoot_cd_max = max(1, ai.shoot_cd_max // 2)
                upgrade_name = '弹幕超之变'
            elif sm_id == 3:  # Damage
                ai.atk = max(10, ai.atk * 5)
                upgrade_name = '伤害超之变'
            elif sm_id == 4:  # Explosion
                ai.atk *= 2
                upgrade_name = '爆炸超之变'
            elif sm_id == 5:  # Defense
                ai.max_hp = -(-ai.max_hp * 25 // 10); ai.hp = ai.max_hp
                upgrade_name = '防御超之变'
        elif pick == 'active_skill':
            # Give AI a random active/ultimate skill
            skill_pool = ['a_shield', 'a_bomb', 'a_beam', 'a_heal', 'a_freeze_zone',
                          'a_meteor', 'a_tornado', 'a_railgun', 'a_emp_pulse']
            sk = _r.choice(skill_pool)
            self._ai_upgrades[-1] = f'active_{sk}'  # save specific skill
            if sk not in ai.active_skills:
                ai.active_skills[sk] = 3
                ai.active_cds[sk] = 0
            upgrade_name = UPGRADE_POOL.get(sk, {}).get('name', sk)
        # Show what AI got
        if upgrade_name:
            self.floating.append(FloatingText(WIDTH*3//4, HEIGHT//2 - 40, 'AI: ' + upgrade_name, NEON_RED, 20, 90))
            self.floating.append(FloatingText(WIDTH*3//4, HEIGHT//2 - 15, '获得加成!', (255, 150, 150), 16, 60))

    def _draw_duel_menu(self):
        """Draw mode selection screen"""
        self.screen.fill((10, 10, 20))
        self.stars.draw(self.screen)
        t = self.fl.render('模式选择', True, NEON_CYAN)
        self.screen.blit(t, (WIDTH//2 - t.get_width()//2, 150))
        modes = [('闯关模式', '普通闯关挑战BOSS', NEON_GREEN), ('单挑模式', '1v1对战模式', NEON_RED)]
        for i, (name, desc, color) in enumerate(modes):
            y = 300 + i * 80
            sel = (i == getattr(self, 'menu_sel', 0))
            bg_color = (40, 40, 80) if sel else (20, 20, 40)
            pygame.draw.rect(self.screen, bg_color, (WIDTH//2 - 150, y, 300, 60), border_radius=8)
            border = NEON_CYAN if sel else GRAY
            pygame.draw.rect(self.screen, border, (WIDTH//2 - 150, y, 300, 60), 3, border_radius=8)
            nt = self.fm.render(('> ' if sel else '') + name, True, color if sel else WHITE)
            self.screen.blit(nt, (WIDTH//2 - nt.get_width()//2, y + 8))
            dt = self.ft.render(desc, True, GRAY)
            self.screen.blit(dt, (WIDTH//2 - dt.get_width()//2, y + 35))
        if self.mt % 60 < 45:
            h = self.ft.render('按ENTER确认  ESC退出', True, GRAY)
            self.screen.blit(h, (WIDTH//2 - h.get_width()//2, 520))

    def _draw_duel_select(self):
        self.screen.fill((10, 10, 20))
        self.stars.draw(self.screen)
        t = self.fl.render("单挑选择", True, NEON_RED)
        self.screen.blit(t, (WIDTH//2 - t.get_width()//2, 30))
        ai_ft = FIGHTERS[self.duel_ai_sel]
        at = self.ft.render("对手：" + ai_ft["name"], True, NEON_YELLOW)
        self.screen.blit(at, (WIDTH//2 - at.get_width()//2, 58))
        for i, ft in enumerate(FIGHTERS):
            col = i % 5; row = i // 5
            cx = 25 + col * 132; cy = 100 + row * 310
            is_player = (i == self.duel_sel)
            is_ai = (i == self.duel_ai_sel)
            if is_player: bg = (40, 20, 20)
            elif is_ai: bg = (20, 20, 40)
            else: bg = (20, 20, 35)
            pygame.draw.rect(self.screen, bg, (cx, cy, 122, 290), border_radius=8)
            if is_player: border_color = NEON_RED
            elif is_ai: border_color = NEON_CYAN
            else: border_color = GRAY
            pygame.draw.rect(self.screen, border_color, (cx, cy, 122, 290), 3, border_radius=8)
            draw_pixel_art(self.screen, ft["ship"], cx + 61, cy + 45, 3, ft["color_map"])
            nm = self.ft.render(ft["name"], True, WHITE)
            self.screen.blit(nm, (cx + 61 - nm.get_width()//2, cy + 90))
            dt = self.ft.render(ft["desc"], True, ft["color_map"].get(1, WHITE))
            self.screen.blit(dt, (cx + 61 - dt.get_width()//2, cy + 128))
            if is_player:
                pygame.draw.rect(self.screen, NEON_RED, (cx - 2, cy - 2, 126, 294), 2, border_radius=8)
                lt = self.ft.render("你", True, NEON_RED)
                self.screen.blit(lt, (cx + 61 - lt.get_width()//2, cy + 150))
            if is_ai:
                pygame.draw.rect(self.screen, NEON_CYAN, (cx - 2, cy - 2, 126, 294), 2, border_radius=8)
                lt = self.ft.render("对手", True, NEON_CYAN)
                self.screen.blit(lt, (cx + 61 - lt.get_width()//2, cy + 150))
        if self.mt % 60 < 45:
            h = self.ft.render("按ENTER确认 R换对手 ESC退出", True, GRAY)
            self.screen.blit(h, (WIDTH//2 - h.get_width()//2, HEIGHT - 30))

    def _draw_duel_play(self):
        """Draw duel gameplay"""
        self.screen.fill((10, 10, 25))
        self.stars.update(); self.stars.draw(self.screen)
        # Draw player
        if self.player and self.player.alive:
            draw_pixel_art(self.screen, self.player.fighter_ship, int(self.player.x), int(self.player.y), 3, self.player.fighter_color_map)
            # HP bar
            ratio = max(0, self.player.hp / max(1, self.player.max_hp))
            pygame.draw.rect(self.screen, DARK_GRAY, (10, 10, 150, 10))
            pygame.draw.rect(self.screen, NEON_GREEN if ratio > 0.5 else NEON_YELLOW if ratio > 0.25 else NEON_RED, (10, 10, int(150 * ratio), 10))
            ht = self.ft.render(f'You: {self.player.hp}/{self.player.max_hp}', True, NEON_CYAN)
            self.screen.blit(ht, (10, 24))
        # Draw AI
        if self.duel_ai and self.duel_ai.alive:
            draw_pixel_art(self.screen, self.duel_ai.fighter_ship, int(self.duel_ai.x), int(self.duel_ai.y), 3, self.duel_ai.fighter_color_map)
            ratio = max(0, self.duel_ai.hp / max(1, self.duel_ai.max_hp))
            pygame.draw.rect(self.screen, DARK_GRAY, (WIDTH - 160, 10, 150, 10))
            pygame.draw.rect(self.screen, NEON_RED if ratio > 0.25 else NEON_YELLOW, (WIDTH - 160, 10, int(150 * ratio), 10))
            at = self.ft.render(f'AI: {self.duel_ai.hp}/{self.duel_ai.max_hp}', True, NEON_RED)
            self.screen.blit(at, (WIDTH - 160 - at.get_width() + 150, 24))
        # Draw bullets
        for b in self.pb: b.draw(self.screen)
        for b in self.eb: b.draw(self.screen)
        self.ps.draw(self.screen)
        # Round info
        rt = self.ft.render(f'Round {self.duel_rounds}  Wins:{self.duel_wins}  Losses:{self.duel_losses}', True, NEON_YELLOW)
        self.screen.blit(rt, (WIDTH//2 - rt.get_width()//2, 10))
        self._draw_active_skills()
        for f in self.floating: f.draw(self.screen)
        esc = self.ft.render('ESC ??', True, GRAY)
        self.screen.blit(esc, (WIDTH//2 - esc.get_width()//2, HEIGHT - 25))

    def _draw_duel_countdown(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        self.screen.blit(overlay, (0, 0))
        sec = self.duel_countdown // 60 + 1
        if sec > 3: sec = 3
        num = str(max(1, sec))
        t = self.fl.render(num, True, NEON_YELLOW)
        self.screen.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2 - t.get_height()//2))
        hint = self.fm.render('Ready...', True, WHITE)
        self.screen.blit(hint, (WIDTH//2 - hint.get_width()//2, HEIGHT//2 + 60))

    def _draw_duel_done(self):
        self._draw_duel_play()
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))
        if self.duel_winner == "player":
            t = self.fl.render("胜利!", True, NEON_GREEN)
            sub = self.fm.render("AI选择加成  ENTER继续", True, WHITE)
        else:
            t = self.fl.render("失败!", True, NEON_RED)
            sub = self.fm.render("你选择加成  ENTER选择", True, NEON_YELLOW)
        self.screen.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2 - 40))
        self.screen.blit(sub, (WIDTH//2 - sub.get_width()//2, HEIGHT//2 + 20))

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

def _save_player_upgrade(player, upgrades_list, uname, uid_key, cat):
    """Save a player upgrade choice so it persists across duel rounds"""
    if cat == 'basic':
        upgrades_list.append(('basic', uname))
    elif cat == 'passive':
        upgrades_list.append(('passive', uname))
    elif cat == 'active' and uid_key:
        upgrades_list.append(('active', uid_key))
    elif cat == 'chapter_skill' and uid_key:
        upgrades_list.append(('chapter_skill', uid_key))
    elif cat == 'mutation' and uid_key:
        upgrades_list.append(('mutation', uid_key))
    elif cat == 'super_mutation' and uid_key:
        upgrades_list.append(('super_mutation', uid_key))

def _restore_player_upgrades(new_p, old_p, upgrades_list):
    """Re-apply all saved player upgrades to the new Player object"""
    for entry in upgrades_list:
        kind = entry[0]
        val = entry[1]
        if kind == 'basic':
            if '移动速度' in val: new_p.speed += 0.5
            elif '攻击速度' in val or '攻速' in val: new_p.atk_speed += 1
            elif '攻击力' in val: new_p.atk += max(1, round(new_p.atk * 0.5))
            elif '复活' in val: new_p.revive_up += 1
            elif '玩家血量' in val: new_p.max_hp += 1; new_p.hp += 1
            elif '玩家回血速' in val: new_p.regen_speed += 1
            elif '玩家回血量' in val: new_p.regen_amount += 1
            elif '子弹' in val or '大' in val: new_p.big_shot = getattr(new_p, 'big_shot', 0) + 1
            elif '科技护甲' in val: new_p.damage_reduce_pct = min(0.8, new_p.damage_reduce_pct + 0.10)
            elif '护盾涂层' in val: new_p.damage_reduce_pct = min(0.8, new_p.damage_reduce_pct + 0.05)
        elif kind == 'passive':
            if '穿透' in val: new_p.pierce = min(4, new_p.pierce + 1)
            elif '追踪' in val or '跟踪' in val: new_p.homing = min(3, new_p.homing + 1)
            elif '弹幕' in val: new_p.shield_shot = min(3, new_p.shield_shot + 1)
            elif '爆炸' in val: new_p.big_bomb = min(3, new_p.big_bomb + 1)
            elif '吸血' in val: new_p.vampire = min(3, new_p.vampire + 1)
            elif '冰冻' in val or '冷冻' in val: new_p.freeze = min(3, new_p.freeze + 1)
            elif '击退' in val: new_p.knockback = min(3, new_p.knockback + 1)
            elif '眩晕' in val: new_p.stun = min(3, new_p.stun + 1)
            elif '弹弹' in val: new_p.bounce = min(3, new_p.bounce + 1)
        elif kind == 'active':
            if val not in new_p.active_skills:
                new_p.active_skills[val] = 1
            else:
                new_p.active_skills[val] = min(new_p.active_skills[val] + 1, 3)
            new_p.active_cds[val] = 0
        elif kind == 'chapter_skill':
            if val.startswith('u_'):
                if val not in new_p.active_skills:
                    new_p.active_skills[val] = 1
                else:
                    new_p.active_skills[val] = min(new_p.active_skills[val] + 1, 1)
            new_p.active_cds[val] = 0
        elif kind == 'mutation':
            if val == 'mutation_1' and old_p.mutation >= 1:
                new_p.mutation = 1
                _apply_mutation_to_player(new_p, 1)
            elif val == 'mutation_2' and old_p.mutation >= 2:
                new_p.mutation = 2
                new_p.shoot_cd_max = max(1, new_p.shoot_cd_max // 3)
                new_p.atk *= 3
            elif val == 'mutation_3' and old_p.mutation >= 3:
                new_p.mutation = 3
                new_p.atk *= 2; new_p.max_hp *= 2; new_p.hp = new_p.max_hp
            elif val == 'mutation_4' and old_p.mutation >= 4:
                new_p.mutation = 4
                new_p.atk *= 5; new_p.max_hp *= 3; new_p.hp = new_p.max_hp
        elif kind == 'super_mutation':
            new_p.super_mut = old_p.super_mut
            sm = old_p.super_mut
            if sm == 1: new_p.shoot_cd_max = 1
            elif sm == 2: new_p.shoot_cd_max = max(1, new_p.shoot_cd_max // 2)
            elif sm == 3: new_p.atk = max(10, new_p.atk * 5)
            elif sm == 4: new_p.atk *= 2
            elif sm == 5: new_p.max_hp = -(-new_p.max_hp * 25 // 10); new_p.hp = new_p.max_hp
    # Carry over persistent fighter attributes from old player
    for attr in ('_mut1_chain_lightning','_mut1_infinite_pierce','_mut1_reflect',
                 '_mut1_ice_trail','_mut1_fire_zone','_mut1_split','_mut1_heal_hit',
                 '_mut1_aoe_hit','_mut1_auto_missile','_mut1_bounce_dmg','_mut3_ultimate',
                 '_mut4_ultimate','mutation_proc_chance','thunder_proc_chance'):
        if hasattr(old_p, attr):
            setattr(new_p, attr, getattr(old_p, attr))

def _apply_mutation_to_player(p, level):
    ft = p.fighter_type
    if level == 1:
        if ft == 0: p._mut1_chain_lightning = 3; p.atk += 1
        elif ft == 1: p.pierce = 4; p._mut1_infinite_pierce = True
        elif ft == 2: p._mut1_reflect = 0.5; p.damage_reduce_pct = min(0.8, p.damage_reduce_pct + 0.10)
        elif ft == 3: p._mut1_ice_trail = True; p.freeze = max(p.freeze, 1)
        elif ft == 4: p._mut1_fire_zone = True; p.atk += 2
        elif ft == 5: p._mut1_split = True; p.atk += 1
        elif ft == 6: p._mut1_heal_hit = 1; p.regen_speed += 2
        elif ft == 7: p._mut1_aoe_hit = 1; p.vampire = min(3, p.vampire + 1)
        elif ft == 8: p._mut1_auto_missile = True; p.atk += 1
        elif ft == 9: p.bounce = 3; p._mut1_bounce_dmg = True

def _reapply_ai_upgrade(ai, pick, ft_sel):
    """Re-apply a single AI upgrade (used to restore upgrades after _start_duel resets AI)"""
    # Handle specific skill saves: 'active_a_bomb', 'super_mut_3', etc.
    if pick.startswith('active_'):
        sk = pick[len('active_'):]
        if sk not in ai.active_skills:
            ai.active_skills[sk] = 3
            ai.active_cds[sk] = 0
        return
    if pick.startswith('super_mut_'):
        sm_id = int(pick[len('super_mut_'):])
        ai.super_mut = sm_id
        if sm_id == 1: ai.shoot_cd_max = 1
        elif sm_id == 2: ai.shield_shot = 99; ai.shoot_cd_max = max(1, ai.shoot_cd_max // 2)
        elif sm_id == 3: ai.atk = max(10, ai.atk * 5)
        elif sm_id == 4: ai.big_bomb = 99; ai.atk *= 2; ai._super_explosion = True
        elif sm_id == 5: ai.max_hp = -(-ai.max_hp * 25 // 10); ai.hp = ai.max_hp
        return
    if pick == 'atk':
        ai.atk += max(1, ai.atk // 2)
    elif pick == 'hp':
        ai.max_hp += 2; ai.hp = ai.max_hp
    elif pick == 'speed':
        ai.speed += 0.5
    elif pick == 'pierce':
        ai.pierce = min(4, ai.pierce + 1)
    elif pick == 'homing':
        ai.homing = min(3, ai.homing + 1)
    elif pick == 'freeze':
        ai.freeze = min(3, ai.freeze + 1)
    elif pick == 'knockback':
        ai.knockback = min(3, ai.knockback + 1)
    elif pick == 'vampire':
        ai.vampire = min(3, ai.vampire + 1)
    elif pick == 'stun':
        ai.stun = min(3, ai.stun + 1)
    elif pick == 'bounce':
        ai.bounce = min(3, ai.bounce + 1)
    elif pick == 'big_bomb':
        ai.big_bomb = min(3, ai.big_bomb + 1)
    elif pick == 'shield_shot':
        ai.shield_shot = min(3, getattr(ai, 'shield_shot', 0) + 1)
    elif pick == 'mutation_1':
        ai.mutation = 1
        ft_id = ft_sel
        if ft_id == 0: ai._mut1_chain_lightning = 3; ai.atk += 1
        elif ft_id == 1: ai.pierce = 4; ai._mut1_infinite_pierce = True
        elif ft_id == 2: ai._mut1_reflect = 0.5; ai.damage_reduce_pct = min(0.99, ai.damage_reduce_pct + 0.10)
        elif ft_id == 3: ai._mut1_ice_trail = True; ai.freeze = max(ai.freeze, 1)
        elif ft_id == 4: ai._mut1_fire_zone = True; ai.atk += 2
        elif ft_id == 5: ai._mut1_split = True; ai.atk += 1
        elif ft_id == 6: ai._mut1_heal_hit = 1; ai.regen_speed += 2
        elif ft_id == 7: ai._mut1_aoe_hit = 1; ai.vampire = min(3, ai.vampire + 1)
        elif ft_id == 8: ai._mut1_auto_missile = True; ai.atk += 1
        elif ft_id == 9: ai.bounce = 3; ai._mut1_bounce_dmg = True
    elif pick == 'mutation_2':
        ai.mutation = 2; ai.atk *= 3
    elif pick == 'mutation_3':
        ai.mutation = 3; ai.atk *= 2; ai.max_hp *= 2; ai.hp = ai.max_hp
    elif pick == 'mutation_4':
        ai.mutation = 4; ai.atk *= 5; ai.max_hp *= 3; ai.hp = ai.max_hp; ai.speed += 2

def main():
    try: g=Game();g.run()
    except Exception as e:
        print(f'Error: {e}');import traceback;traceback.print_exc();pygame.quit();sys.exit(1)
if __name__=='__main__': main()
