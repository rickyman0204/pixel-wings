"""Pixel Wings - 像素之翼"""
import pygame, random, math, json, os, sys, struct, wave, io

WIDTH, HEIGHT = 700, 900
FPS = 60
BLACK = (0,0,0); WHITE = (255,255,255); DARK_BG = (15,15,25)
NEON_BLUE = (0,180,255); NEON_CYAN = (0,255,230); NEON_PINK = (255,50,150)
NEON_YELLOW = (255,230,0); NEON_GREEN = (50,255,100); NEON_ORANGE = (255,140,0)
NEON_RED = (255,50,50); NEON_PURPLE = (180,50,255); GRAY = (80,80,100)
DARK_GRAY = (40,40,60); GOLD = (255,200,50)
FONT_PATH = r"C:\Windows\Fonts\msyh.ttc"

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

FIGHTERS = [
    {
        'name': '雷霆战机',
        'subtitle': 'Thunder Fighter',
        'desc': '高速连射型',
        'detail': '速度+20% 射速+30%',
        'detail2': '技能: 散射弹幕',
        'ship': FIGHTER_THUNDER_SHIP,
        'colors': FIGHTER_THUNDER_COLORS,
        'color_map': {1: NEON_CYAN, 2: NEON_BLUE, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 4.8, 'shoot_cd': 20,
        'active': {'a_barrage_scatter': 1},
        'bullet_color': NEON_CYAN,
    },
    {
        'name': '暗影战机',
        'subtitle': 'Shadow Fighter',
        'desc': '穿甲闪避型',
        'detail': '自带穿透 闪避冲刺',
        'detail2': '技能: 暗影冲刺',
        'ship': FIGHTER_SHADOW_SHIP,
        'colors': FIGHTER_SHADOW_COLORS,
        'color_map': {1: NEON_PURPLE, 2: NEON_PINK, 3: WHITE},
        'hp': 2, 'max_hp': 2, 'speed': 4.2, 'shoot_cd': 28,
        'active': {'a_dash': 1},
        'bullet_color': NEON_PURPLE,
        'pierce': 1,
    },
    {
        'name': '重装甲机',
        'subtitle': 'Heavy Armor',
        'desc': '重装防御型',
        'detail': '血量x2 护盾防御',
        'detail2': '技能: 能量护盾',
        'ship': FIGHTER_HEAVY_SHIP,
        'colors': FIGHTER_HEAVY_COLORS,
        'color_map': {1: NEON_ORANGE, 2: GOLD, 3: NEON_YELLOW},
        'hp': 4, 'max_hp': 4, 'speed': 3.2, 'shoot_cd': 35,
        'active': {'a_shield': 1},
        'bullet_color': NEON_ORANGE,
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
    'ghost_adv':ENEMY_GHOST,'gravity_adv':ENEMY_GRAVITY}


# ============================================================
# Part 2: Helper Classes
# ============================================================

def draw_pixel_art(surface, grid, x, y, pixel_size=3, color_map=None, alpha=255):
    h = len(grid)
    w = len(grid[0]) if h > 0 else 0
    ox = x - (w * pixel_size) // 2
    oy = y - (h * pixel_size) // 2
    for row_i, row in enumerate(grid):
        for col_i, val in enumerate(row):
            if val > 0:
                if color_map and val in color_map:
                    c = color_map[val]
                else:
                    c = WHITE
                px = ox + col_i * pixel_size
                py = oy + row_i * pixel_size
                if alpha < 255:
                    s = pygame.Surface((pixel_size, pixel_size), pygame.SRCALPHA)
                    s.fill((*c, alpha))
                    surface.blit(s, (px, py))
                else:
                    pygame.draw.rect(surface, c, (px, py, pixel_size, pixel_size))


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
        alpha = max(0, int(255 * self.life / self.max_life))
        sz = max(1, int(self.size * self.life / self.max_life))
        if alpha < 255:
            s = pygame.Surface((sz, sz), pygame.SRCALPHA)
            s.fill((*self.color, alpha))
            surface.blit(s, (int(self.x - sz // 2), int(self.y - sz // 2)))
        else:
            pygame.draw.rect(surface, self.color,
                             (int(self.x - sz // 2), int(self.y - sz // 2), sz, sz))


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, count=10, color=WHITE, speed_range=(1, 4),
             life_range=(15, 40), size=3, gravity=0):
        for _ in range(count):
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
                surface.set_at((int(self.x), int(self.y)), self.color)
        else:
            if alpha < 255:
                s = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
                s.fill((*self.color, alpha))
                surface.blit(s, (int(self.x), int(self.y)))
            else:
                pygame.draw.rect(surface, self.color,
                                 (int(self.x), int(self.y), self.size, self.size))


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
    def __init__(self, x, y, text, color=WHITE, size=20, duration=40):
        self.x, self.y = x, y
        self.text = text
        self.color = color
        self.size = size
        self.life = duration
        self.max_life = duration
        self.alive = True
        self.font = pygame.font.Font(FONT_PATH, size)

    def update(self):
        self.y -= 1
        self.life -= 1
        if self.life <= 0:
            self.alive = False

    def draw(self, surface):
        if not self.alive:
            return
        alpha = max(0, int(255 * self.life / self.max_life))
        txt_surf = self.font.render(self.text, True, self.color)
        if alpha < 255:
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
            s = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.circle(s, (*self.color, alpha),
                               (size // 2, size // 2), int(self.radius), self.width)
            surface.blit(s, (int(self.x - size // 2), int(self.y - size // 2)))

    def hit_test(self, ex, ey, ew, eh):
        if not self.alive: return False
        return abs(self.x-ex)<(self.radius+ew//2) and abs(self.y-ey)<(self.radius+eh//2)


class SoundGenerator:
    def __init__(self, sample_rate=22050):
        self.sample_rate = sample_rate
        self.sounds = {}
        self._generate_all()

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
        self.pierce = 0
        self.pierce_count = 0
        self.homing = 0
        self.shield_shot = 0
        self.big_bomb = 0
        self.laser = 0
        self.vampire = 0
        self.freeze = 0
        self.knockback = 0
        self.bounce = 0; self.fusion = 0
        self.revive_up = 0
        self.player_hp_up = 0
        self.regen_speed = 1
        self.regen_amount = 1
        self.active_skills = {
            'a_shield': 0, 'a_bomb': 0, 'a_slow': 0, 'a_clone': 0,
            'a_beam': 0, 'a_barrage': 0, 'a_dash': 0, 'a_magnet': 0,
            'a_drone': 0, 'a_heal': 0,
        }
        self.active_cds = {k: 0 for k in self.active_skills}
        self.clone_timer = 0; self.laser_timer = 0
        self.clones = []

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
        if self.invincible > 0: self.invincible -= 1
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
            if self.clone_timer <= 0: self.clones = []

    def take_damage(self, dmg=1):
        if self.invincible > 0: return False
        self.hp -= dmg
        self.invincible = 90
        if self.hp <= 0:
            if self.revive_up > 0:
                self.hp = self.max_hp; self.revive_up -= 1; self.invincible = 120
                return False
            self.alive = False; return True
        return False

    def draw(self, surface):
        ship=getattr(self,'fighter_ship',PLAYER_SHIP)
        cmap=getattr(self,'fighter_color_map',{1:NEON_CYAN,2:NEON_BLUE,3:NEON_GREEN})
        for cx, cy in self.clones:
            draw_pixel_art(surface, ship, int(cx), int(cy), 3, cmap, alpha=120)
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
        self.pierce = False; self.pierce_count = 0; self.homing = 0; self.target = None
        self.big_bomb = False; self.bounce = False; self.bounce_count = 0; self.fusion = 0
        self.freeze = 0; self.knockback = 0; self.laser = False; self.vampire = 0
        self.explosive = False; self.homing_bullet = False; self.freeze_bullet = False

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
        if self.homing_bullet and enemies is not None:
            target = enemies
            if target and getattr(target, 'alive', False):
                dx = target.x - self.x; dy = target.y - self.y
                d = math.hypot(dx, dy)
                if d > 0:
                    self.vx += (dx / d) * 0.03; self.vy += (dy / d) * 0.03
                    spd = math.hypot(self.vx, self.vy)
                    if spd > 5: self.vx = self.vx / spd * 5; self.vy = self.vy / spd * 5
        self.x += self.vx; self.y += self.vy
        # Bounce no longer bounces off walls - splits on enemy hit instead
        self.check_bounds()

    def draw(self, surface):
        if not self.alive: return
        if getattr(self, 'laser', False):
            # Draw laser beam - tall glowing line
            pygame.draw.line(surface, (0, 255, 200), (int(self.x), int(self.y)), (int(self.x), int(self.y - 60)), 4)
            pygame.draw.line(surface, (200, 255, 255), (int(self.x), int(self.y)), (int(self.x), int(self.y - 60)), 2)
        else:
            sz = self.size
            pygame.draw.rect(surface, self.color,
                             (int(self.x - sz // 2), int(self.y - sz // 2), sz, sz))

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
        'grunt':        {'hp': 1,  'speed': 1.8, 'shoot_cd': 99999, 'color': (200, 200, 200), 'bullet_dmg': 0, 'contact_dmg': 1},
        'basic':        {'hp': 1,  'speed': 1.5, 'shoot_cd': 90,   'color': NEON_RED,         'bullet_dmg': 1, 'contact_dmg': 1},
        'fast':         {'hp': 1,  'speed': 3.5, 'shoot_cd': 70,   'color': NEON_CYAN,        'bullet_dmg': 1, 'contact_dmg': 1},
        'tank':         {'hp': 6,  'speed': 0.8, 'shoot_cd': 60,   'color': NEON_ORANGE,      'bullet_dmg': 2, 'contact_dmg': 2},
        'spread':       {'hp': 3,  'speed': 1.2, 'shoot_cd': 80,   'color': NEON_PINK,        'bullet_dmg': 1, 'contact_dmg': 1},
        'shooter':      {'hp': 3,  'speed': 1.0, 'shoot_cd': 45,   'color': NEON_YELLOW,      'bullet_dmg': 1, 'contact_dmg': 1},
        'zigzag':       {'hp': 2,  'speed': 2.0, 'shoot_cd': 80,   'color': NEON_GREEN,       'bullet_dmg': 1, 'contact_dmg': 1},
        'sniper':       {'hp': 2,  'speed': 0.8, 'shoot_cd': 120,  'color': NEON_PURPLE,      'bullet_dmg': 3, 'contact_dmg': 1},
        'rusher':       {'hp': 2,  'speed': 4.0, 'shoot_cd': 200,  'color': NEON_RED,         'bullet_dmg': 0, 'contact_dmg': 3},
        'splitter':     {'hp': 4,  'speed': 1.0, 'shoot_cd': 100,  'color': NEON_ORANGE,      'bullet_dmg': 1, 'contact_dmg': 1},
        'bomber':       {'hp': 4,  'speed': 1.2, 'shoot_cd': 100,  'color': NEON_RED,         'bullet_dmg': 2, 'contact_dmg': 2},
        'spiral':       {'hp': 3,  'speed': 1.0, 'shoot_cd': 30,   'color': NEON_PURPLE,      'bullet_dmg': 1, 'contact_dmg': 1},
        'teleport':     {'hp': 3,  'speed': 1.5, 'shoot_cd': 80,   'color': NEON_CYAN,        'bullet_dmg': 1, 'contact_dmg': 1},
        'shield':       {'hp': 5,  'speed': 1.0, 'shoot_cd': 70,   'color': NEON_BLUE,        'bullet_dmg': 1, 'contact_dmg': 2},
        'healer':       {'hp': 3,  'speed': 0.8, 'shoot_cd': 120,  'color': NEON_GREEN,       'bullet_dmg': 1, 'contact_dmg': 1},
        'mirror':       {'hp': 3,  'speed': 1.2, 'shoot_cd': 60,   'color': NEON_PINK,        'bullet_dmg': 1, 'contact_dmg': 1},
        'parasite':     {'hp': 2,  'speed': 2.0, 'shoot_cd': 70,   'color': NEON_RED,         'bullet_dmg': 1, 'contact_dmg': 2},
        'swarm':        {'hp': 1,  'speed': 2.5, 'shoot_cd': 200,  'color': NEON_YELLOW,      'bullet_dmg': 0, 'contact_dmg': 1},
        'turret':       {'hp': 5,  'speed': 0.5, 'shoot_cd': 40,   'color': NEON_ORANGE,      'bullet_dmg': 2, 'contact_dmg': 2},
        'ghost':        {'hp': 3,  'speed': 1.5, 'shoot_cd': 60,   'color': GRAY,             'bullet_dmg': 1, 'contact_dmg': 1},
        'gravity':      {'hp': 5,  'speed': 0.6, 'shoot_cd': 50,   'color': NEON_PURPLE,      'bullet_dmg': 1, 'contact_dmg': 2},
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
        self.grav_radius = 80 if 'gravity' in etype else 0
        self.grav_radius = 80 if 'gravity' in etype else 0; self.freeze_timer = 0

    def update(self, enemies=None):
        self.move_timer += 1; et = self.etype
        if self.shield_active and et in ('shield', 'shield_adv'): pass
        # Movement
        if et in ('grunt', 'basic'): self.y += self.speed
        elif et == 'fast': self.y += self.speed
        elif et == 'tank': self.y += self.speed
        elif et == 'spread': self.y += self.speed
        elif et == 'shooter': self.y += self.speed * 0.7
        elif et == 'zigzag':
            self.zigzag_timer += 1
            if self.zigzag_timer >= 30: self.zigzag_dir *= -1; self.zigzag_timer = 0
            self.x += self.zigzag_dir * 2; self.y += self.speed
        elif et == 'sniper': self.y += self.speed * 0.5
        elif et == 'rusher': self.speed = min(5, self.speed + 0.01); self.y += self.speed
        elif et == 'splitter': self.y += self.speed * 0.9
        elif et == 'bomber': self.y += self.speed * 0.8
        elif et == 'spiral':
            self.x += math.sin(self.move_timer * 0.06) * 2; self.y += self.speed * 0.8
        elif et == 'teleport':
            self.y += self.speed * 0.5; self.teleport_timer -= 1
            if self.teleport_timer <= 0: self.x = random.randint(40, WIDTH - 40); self.teleport_timer = random.randint(80, 160)
        elif et == 'shield': self.y += self.speed
        elif et == 'healer':
            self.y += self.speed * 0.5
            if enemies:
                self.heal_timer += 1
                if self.heal_timer >= 60:
                    self.heal_timer = 0
                    for e2 in enemies:
                        if e2 is not self and e2.alive and math.hypot(e2.x - self.x, e2.y - self.y) < 100:
                            e2.hp = min(e2.max_hp, e2.hp + 1)
        elif et == 'mirror': self.y += self.speed
        elif et == 'parasite': self.y += self.speed; self.x += math.sin(self.move_timer * 0.08) * 2
        elif et == 'swarm': self.y += self.speed; self.x += math.sin(self.move_timer * 0.15) * 3
        elif et == 'turret': self.y += self.speed * 0.3; self.turret_angle += 0.02
        elif et == 'ghost':
            self.y += self.speed; self.ghost_timer += 1
            if self.ghost_timer >= 120: self.ghost_phase = not self.ghost_phase; self.ghost_timer = 0
        elif et == 'gravity': self.y += self.speed * 0.5
        # Advanced movement
        elif et == 'basic_adv': self.y += self.speed
        elif et == 'fast_adv': self.y += self.speed
        elif et == 'tank_adv': self.y += self.speed
        elif et == 'spread_adv': self.y += self.speed * 0.8
        elif et == 'shooter_adv': self.y += self.speed * 0.7
        elif et == 'zigzag_adv':
            self.zigzag_timer += 1
            if self.zigzag_timer >= 30: self.zigzag_dir *= -1; self.zigzag_timer = 0
            self.x += self.zigzag_dir * 3; self.y += self.speed
        elif et == 'sniper_adv': self.y += self.speed * 0.5
        elif et == 'rusher_adv': self.speed = min(6, self.speed + 0.02); self.y += self.speed
        elif et == 'splitter_adv': self.y += self.speed * 0.9
        elif et == 'bomber_adv': self.y += self.speed * 0.8
        elif et == 'spiral_adv':
            self.x += math.sin(self.move_timer * 0.08) * 2.5; self.y += self.speed * 0.8
        elif et == 'teleport_adv':
            self.y += self.speed * 0.5; self.teleport_timer -= 1
            if self.teleport_timer <= 0: self.x = random.randint(40, WIDTH - 40); self.teleport_timer = random.randint(60, 120)
        elif et == 'shield_adv': self.y += self.speed
        elif et == 'healer_adv':
            self.y += self.speed * 0.5
            if enemies:
                self.heal_timer += 1
                if self.heal_timer >= 40:
                    self.heal_timer = 0
                    for e2 in enemies:
                        if e2 is not self and e2.alive and math.hypot(e2.x - self.x, e2.y - self.y) < 150:
                            e2.hp = min(e2.max_hp, e2.hp + 2)
        elif et == 'mirror_adv': self.y += self.speed
        elif et == 'parasite_adv': self.y += self.speed; self.x += math.sin(self.move_timer * 0.1) * 3
        elif et == 'swarm_adv': self.y += self.speed; self.x += math.sin(self.move_timer * 0.2) * 4
        elif et == 'turret_adv': self.y += self.speed * 0.3
        elif et == 'ghost_adv':
            self.y += self.speed; self.ghost_timer += 1
            if self.ghost_timer >= 90: self.ghost_phase = not self.ghost_phase; self.ghost_timer = 0
        elif et == 'gravity_adv': self.y += self.speed * 0.5
        self.x = max(12, min(WIDTH - 12, self.x))
        if self.y > HEIGHT + 30: self.alive = False
        if self.shoot_timer > 0: self.shoot_timer -= 1

    def shoot(self, player=None):
        bullets = []
        if self.shoot_timer > 0: return bullets
        self.shoot_timer = self.shoot_cd; spd = 3; et = self.etype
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
        return bullets

    def take_damage(self, dmg=1):
        if 'ghost' in self.etype and self.ghost_phase: return False
        if self.shield_active: self.shield_active = False; return False
        self.hp -= dmg
        if self.hp <= 0: self.alive = False; return True
        return False

    def draw(self, surface):
        if not self.alive: return
        alpha = 80 if ('ghost' in self.etype and self.ghost_phase) else 255
        art = ENEMY_ART.get(self.etype, ENEMY_BASIC)
        draw_pixel_art(surface, art, int(self.x), int(self.y), 3, {1: self.color, 2: WHITE, 3: NEON_YELLOW}, alpha=alpha)
        if self.shield_active:
            s = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.circle(s, (*NEON_BLUE, 100), (15, 15), 15, 2)
            surface.blit(s, (int(self.x - 15), int(self.y - 15)))
        if 'gravity' in self.etype and self.grav_radius > 0:
            s = pygame.Surface((self.grav_radius * 2, self.grav_radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*NEON_PURPLE, 30), (self.grav_radius, self.grav_radius), self.grav_radius, 1)
            surface.blit(s, (int(self.x - self.grav_radius), int(self.y - self.grav_radius)))
        if self.hp < self.max_hp:
            bw = 20; bx = int(self.x - bw // 2); by = int(self.y - 18)
            pygame.draw.rect(surface, DARK_GRAY, (bx, by, bw, 4))
            pygame.draw.rect(surface, NEON_GREEN, (bx, by, int(bw * max(0, self.hp / self.max_hp)), 4))


# ============================================================
# Part 2: Helper Classes
# ============================================================

def draw_pixel_art(surface, grid, x, y, pixel_size=3, color_map=None, alpha=255):
    h = len(grid)
    w = len(grid[0]) if h > 0 else 0
    ox = x - (w * pixel_size) // 2
    oy = y - (h * pixel_size) // 2
    for row_i, row in enumerate(grid):
        for col_i, val in enumerate(row):
            if val > 0:
                if color_map and val in color_map:
                    c = color_map[val]
                else:
                    c = WHITE
                px = ox + col_i * pixel_size
                py = oy + row_i * pixel_size
                if alpha < 255:
                    s = pygame.Surface((pixel_size, pixel_size), pygame.SRCALPHA)
                    s.fill((*c, alpha))
                    surface.blit(s, (px, py))
                else:
                    pygame.draw.rect(surface, c, (px, py, pixel_size, pixel_size))



BOSS_CONFIGS = {
    5:  {'name': '铁翼战将', 'hp': 15,  'phases': 2, 'color': NEON_RED,    'speed': 1.5, 'size': 40},
    10: {'name': '暗影猎手', 'hp': 45,  'phases': 2, 'color': NEON_PURPLE, 'speed': 2.0, 'size': 42},
    15: {'name': '毁灭者',       'hp': 75,  'phases': 2, 'color': NEON_ORANGE, 'speed': 1.2, 'size': 44},
    20: {'name': '钢铁巨兽', 'hp': 105, 'phases': 2, 'color': GRAY,        'speed': 1.0, 'size': 46},
    25: {'name': '暗影之王', 'hp': 135, 'phases': 2, 'color': NEON_PINK,   'speed': 2.5, 'size': 48},
    30: {'name': '毁灭领主', 'hp': 165, 'phases': 2, 'color': NEON_RED,    'speed': 1.5, 'size': 50},
    35: {'name': '终极霸主', 'hp': 195, 'phases': 2, 'color': NEON_CYAN,   'speed': 2.0, 'size': 52},
    40: {'name': '暗黑帝王', 'hp': 225, 'phases': 2, 'color': NEON_PURPLE, 'speed': 1.8, 'size': 54},
    45: {'name': '毁灭之王', 'hp': 255, 'phases': 2, 'color': NEON_ORANGE, 'speed': 2.2, 'size': 56},
    50: {'name': '终极霸主', 'hp': 285, 'phases': 2, 'color': GOLD,        'speed': 2.5, 'size': 60},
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
        self.move_timer = 0; self.shoot_timer = 60; self.shoot_cd = 20
        self.name = cfg['name']; self.invincible = 0
        self.freeze_timer = 0; self.freeze_level = 0; self._phase1_summon = False

    def update(self, enemies=None):
        if self.invincible > 0: self.invincible -= 1
        if self.freeze_timer > 0: self.freeze_timer -= 1; return
        if self.y < self.target_y: self.y += 2; return
        self.move_timer += 1
        if self.phase == 0 and self.hp <= self.max_hp // 3:
            self.phase = 1; self.invincible = 60; self._phase1_summon = True; self.shoot_cd = 15
        self.x += math.sin(self.move_timer * 0.02) * (self.speed + self.phase * 0.5)
        self.y = self.target_y + math.sin(self.move_timer * 0.015) * 30
        self.x = max(self.size, min(WIDTH - self.size, self.x))
        if self.shoot_timer > 0: self.shoot_timer -= 1

    def shoot(self, player=None):
        bullets = []
        if self.shoot_timer > 0 or self.y < self.target_y: return bullets
        self.shoot_timer = self.shoot_cd; spd = 4
        if self.phase == 0:
            for offset in [-30, 0, 30]:
                bullets.append(Bullet(self.x + offset, self.y + self.h // 2, 0, spd, self.color, 9, 1, False))
        else:
            if player:
                dx = player.x - self.x; dy = player.y - self.y; d = math.hypot(dx, dy)
                if d > 0:
                    for offset in [-20, 20]:
                        bullets.append(Bullet(self.x + offset, self.y + self.h // 2, dx / d * spd * 1.2, dy / d * spd * 1.2, self.color, 9, 2, False))
        for b in bullets: b.friendly = False
        return bullets

    def should_summon(self): return 5 if self.phase == 0 else 1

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
            s = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*NEON_RED, 60), (self.size, self.size), self.size, 3)
            surface.blit(s, (int(self.x - self.size), int(self.y - self.size)))
        bw = 80; bx = int(self.x - bw // 2); by = int(self.y - self.size - 10)
        pygame.draw.rect(surface, DARK_GRAY, (bx, by, bw, 6))
        ratio = max(0, self.hp / self.max_hp)
        bar_color = NEON_GREEN if ratio > 0.5 else NEON_YELLOW if ratio > 0.25 else NEON_RED
        pygame.draw.rect(surface, bar_color, (bx, by, int(bw * ratio), 6))
        font = pygame.font.Font(FONT_PATH, 14)
        name_surf = font.render(self.name, True, self.color)
        surface.blit(name_surf, (int(self.x - name_surf.get_width() // 2), by - 18))


# ============================================================
# Part 7: Base Class
# ============================================================

class Base:
    def __init__(self, bonus=0):
        self.x = WIDTH // 2; self.y = HEIGHT - 30; self.w = WIDTH; self.h = 30
        self.max_hp = 20 + bonus; self.hp = self.max_hp; self.alive = True
        self.regen_timer = 0; self.regen_speed = 1; self.regen_amount = 1

    def update(self):
        if not self.alive: return
        self.regen_timer += 1
        interval = max(60, 300 - (self.regen_speed - 1) * 30)
        if self.regen_timer >= interval:
            self.regen_timer = 0
            if self.hp < self.max_hp:
                self.hp = min(self.max_hp, self.hp + self.regen_amount)

    def take_damage(self, dmg=1):
        self.hp -= dmg
        if self.hp <= 0: self.alive = False; return True
        return False

    def draw(self, surface):
        if not self.alive: return
        pygame.draw.rect(surface, NEON_BLUE, (0, int(self.y - self.h // 2), self.w, self.h))
        pygame.draw.rect(surface, NEON_CYAN, (2, int(self.y - self.h // 2 + 2), self.w - 4, self.h - 4))
        # HP bar
        bw = 200; bx = WIDTH // 2 - bw // 2; by = int(self.y - self.h // 2 - 12)
        pygame.draw.rect(surface, DARK_GRAY, (bx, by, bw, 6))
        ratio = max(0, self.hp / self.max_hp)
        bar_color = NEON_GREEN if ratio > 0.5 else NEON_YELLOW if ratio > 0.25 else NEON_RED
        pygame.draw.rect(surface, bar_color, (bx, by, int(bw * ratio), 6))
        # HP text
        try:
            font = pygame.font.Font(FONT_PATH, 14)
            txt = font.render(f'基地 {self.hp}/{self.max_hp}', True, WHITE)
            surface.blit(txt, (WIDTH // 2 - txt.get_width() // 2, by - 18))
        except: pass

    def rect(self):
        return pygame.Rect(0, int(self.y - self.h // 2), self.w, self.h)

# ============================================================
# Part 8: Upgrade Pool
# ============================================================

UPGRADE_POOL = {
    'atk_speed': {'name': '攻击速度', 'desc': '每级射速+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 10},
    'revive': {'name': '快速复活', 'desc': '每级复活时间-35% (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 50},
    'player_hp': {'name': '玩家血量', 'desc': '每级最大HP+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 15},
    'big_shot': {'name': '子弹增大', 'desc': '每级子弹变大 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'base_hp': {'name': '基地血量', 'desc': '每级基地HP+5 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 12},
    'regen_speed': {'name': '玩家回血速', 'desc': '每级回血间隔缩短 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 25},
    'regen_amount': {'name': '玩家回血量', 'desc': '每级回血量+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 25},
    'base_regen_speed': {'name': '基地回血速', 'desc': '每级基地回血间隔缩短 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'base_regen_amount': {'name': '基地回血量', 'desc': '每级基地回血量+1 (无限叠加)', 'max': 999, 'category': 'basic', 'cost': 20},
    'pierce': {'name': '穿透', 'desc': 'Lv1: 穿透1个敌人  Lv2: 无限穿透', 'max': 2, 'category': 'passive', 'cost': 30},
    'homing': {'name': '追踪', 'desc': 'Lv1: 子弹轻度追踪  Lv2: 追踪强度翻倍', 'max': 2, 'category': 'passive', 'cost': 35},
    'shield_shot': {'name': '弹幕护卫', 'desc': 'Lv1: -20/+20度各2发  Lv2: -20/0/+20度各1发(无主弹)', 'max': 2, 'category': 'passive', 'cost': 40},
    'big_bomb': {'name': '爆炸弹', 'desc': 'Lv1: 8%概率发射爆炸弹  Lv2: 概率升至16%', 'max': 2, 'category': 'passive', 'cost': 45},
    'laser': {'name': '激光', 'desc': 'Lv1: 每8秒发射激光束  Lv2: 缩短至每5秒', 'max': 2, 'category': 'passive', 'cost': 50},
    'vampire': {'name': '吸血', 'desc': 'Lv1: 击杀敌人回复3%HP  Lv2: 回复6%HP', 'max': 2, 'category': 'passive', 'cost': 40},
    'freeze': {'name': '冰冻', 'desc': 'Lv1: 子弹减速敌人20%  Lv2: 减速40%', 'max': 2, 'category': 'passive', 'cost': 35},
    'knockback': {'name': '击退', 'desc': 'Lv1: 子弹击退敌人  Lv2: 击退距离翻倍', 'max': 2, 'category': 'passive', 'cost': 30},
    'bounce': {'name': '弹弹乐', 'desc': 'Lv1: 击中敌人弹射4颗半伤子弹  Lv2: 弹射8颗', 'max': 2, 'category': 'passive', 'cost': 35},
    'fusion': {'name': '核聚变', 'desc': 'Lv1: 命中分裂2颗1.5倍伤(需满穿透)  Lv2: 分裂4颗', 'max': 2, 'category': 'passive', 'cost': 45},
    'a_shield': {'name': '护盾', 'desc': 'Lv1: 无敌3秒 (CD 20s)', 'max': 1, 'category': 'active', 'cost': 60},
    'a_bomb': {'name': '全屏炸弹', 'desc': 'Lv1: 清屏并造成大伤害 (CD 30s)', 'max': 1, 'category': 'active', 'cost': 80},
    'a_slow': {'name': '时间减速', 'desc': 'Lv1: 全体敌人减速5秒 (CD 25s)', 'max': 1, 'category': 'active', 'cost': 50},
    'a_clone': {'name': '分身', 'desc': 'Lv1: 召唤2个分身8秒 (CD 20s)', 'max': 1, 'category': 'active', 'cost': 70},
    'a_beam': {'name': '粒子光束', 'desc': 'Lv1: 发射正面大范围光束 (CD 15s)', 'max': 1, 'category': 'active', 'cost': 55},
    'a_barrage': {'name': '弹幕风暴', 'desc': 'Lv1: 向16方向发射子弹 (CD 25s)', 'max': 1, 'category': 'active', 'cost': 65},
    'a_dash': {'name': '冲刺', 'desc': 'Lv1: 短距冲刺+短暂无敌 (CD 8s)', 'max': 1, 'category': 'active', 'cost': 40},
    'a_magnet': {'name': '磁铁', 'desc': 'Lv1: 吸收屏幕上所有道具 (CD 15s)', 'max': 1, 'category': 'active', 'cost': 45},
    'a_drone': {'name': '僚机', 'desc': 'Lv1: 召唤跟随射击僚机8秒 (CD 20s)', 'max': 1, 'category': 'active', 'cost': 60},
    'a_heal': {'name': '治疗', 'desc': 'Lv1: 立即回复3HP (CD 12s)', 'max': 1, 'category': 'active', 'cost': 35},
    'a_barrage_scatter': {'name': '弹幕散射', 'desc': '向扇形区域发射10枚子弹 (CD 20s)', 'max': 1, 'category': 'active', 'cost': 0},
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
    50: [('basic_adv', 5)],
}

class Game:
    SM='menu';SFS='select';SPA='playing';SPS='pause';SUP='upgrade';SGO='gameover';SVI='victory'
    def __init__(self):
        pygame.init();pygame.mixer.init()
        self.screen=pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption('像素之翼 Pixel Wings')
        self.clock=pygame.time.Clock();self.running=True
        self.state=Game.SM;self.mt=0
        try:
            self.fl=pygame.font.Font(FONT_PATH,36)
            self.fs=pygame.font.Font(FONT_PATH,22)
            self.fm=pygame.font.Font(FONT_PATH,18)
            self.ft=pygame.font.Font(FONT_PATH,14)
        except: self.fl=self.fs=self.fm=self.ft=pygame.font.Font(None,22)
        self.stars=StarField();self.ps=ParticleSystem();self.sound=SoundGenerator()
        self.player=None
        self.enemies=[];self.pb=[];self.eb=[];self.shockwaves=[];self.floating=[]
        self.wave=0;self.max_wave=50;self.wave_cd=0
        self.combo=0;self.combo_timer=0;self.max_combo=0
        self.ucc=[];self.ucs=0;self.upgrade_counts={}
        self.revive_timer=0;self.game_over=False;self.q_hold=0
        self.base_hp_bonus=0;self.base_obj=None
        self.wave_started=False
        self.fighter_sel=0

    def start_game(self):
        ft=FIGHTERS[self.fighter_sel]
        self.player=Player()
        self.player.hp=ft['hp'];self.player.max_hp=ft['max_hp']
        self.player.speed=ft['speed']
        self.player.shoot_cd_max=ft['shoot_cd']
        if ft.get('pierce'): self.player.pierce=ft['pierce']
        self.player.fighter_type=self.fighter_sel
        self.player.fighter_color_map=ft['color_map']
        self.player.fighter_ship=ft['ship']
        self.player.fighter_bullet_color=ft['bullet_color']
        self.base_obj=Base(bonus=self.base_hp_bonus)
        self.enemies=[];self.pb=[];self.eb=[];self.shockwaves=[];self.floating=[]
        self.wave=1;self.wave_cd=0;self.combo=0;self.combo_timer=0;self.max_combo=0
        self.upgrade_counts={};self.revive_timer=0;self.game_over=False
        active=dict(ft['active']);active_cds={k:0 for k in active}
        self.player.active_skills=active;self.player.active_cds=active_cds
        self.wave_started=False;self.state=Game.SPA
        self._spawn_wave()

    def _spawn_wave(self):
        """Spawn enemies for the current wave"""
        wave_num = self.wave
        is_boss = (wave_num % 5 == 0)
        
        if is_boss:
            boss = Boss(wave_num)
            self.enemies.append(boss)
            self.sound.play('boss')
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
                # Advanced enemies from wave 26+
                if wave_num >= 26: available.extend(['basic_adv', 'fast_adv', 'tank_adv'])
                if wave_num >= 30: available.extend(['spread_adv', 'shooter_adv', 'zigzag_adv'])
                if wave_num >= 35: available.extend(['sniper_adv', 'rusher_adv', 'splitter_adv'])
                if wave_num >= 40: available.extend(['bomber_adv', 'spiral_adv', 'teleport_adv'])
                if wave_num >= 45: available.extend(['shield_adv', 'healer_adv', 'mirror_adv', 'parasite_adv', 'swarm_adv', 'turret_adv', 'ghost_adv', 'gravity_adv'])
                
                count = min(5 + wave_num // 2, 25)
                comp = [(random.choice(available), 1) for _ in range(count)]
            
            for etype, cnt in comp:
                for i in range(cnt):
                    x = random.randint(40, WIDTH - 40)
                    y = random.randint(-200, -30)
                    e = Enemy(etype, x, y, wave_num)
                    self.enemies.append(e)
        
        # Show wave name
        wn = WAVE_NAMES.get(wave_num, ('未知', ''))
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 - 50, f'第 {wave_num} 波', NEON_YELLOW, 32))
        self.floating.append(FloatingText(WIDTH//2, HEIGHT//2 - 10, wn[0], NEON_CYAN, 22))
        self.wave_started = True

    def handle_events(self):
        for ev in pygame.event.get():
            if ev.type==pygame.QUIT: self.running=False;return
            if ev.type==pygame.KEYDOWN:
                if self.state==Game.SM:
                    if ev.key==pygame.K_RETURN: self.state=Game.SFS;self.fighter_sel=0
                elif self.state==Game.SFS:
                    if ev.key==pygame.K_LEFT: self.fighter_sel=max(0,self.fighter_sel-1)
                    elif ev.key==pygame.K_RIGHT: self.fighter_sel=min(2,self.fighter_sel+1)
                    elif ev.key==pygame.K_RETURN: self.start_game()
                    elif ev.key==pygame.K_ESCAPE: self.state=Game.SM
                elif self.state==Game.SPA:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SPS
                elif self.state==Game.SPS:
                    if ev.key==pygame.K_ESCAPE: self.state=Game.SPA
                elif self.state==Game.SUP:
                    if ev.key==pygame.K_LEFT: self.ucs=max(0,self.ucs-1)
                    elif ev.key==pygame.K_RIGHT: self.ucs=min(len(self.ucc)-1,self.ucs+1)
                    elif ev.key==pygame.K_RETURN: self._apply_upgrade()
                elif self.state in (Game.SGO,Game.SVI):
                    if ev.key==pygame.K_RETURN: self.state=Game.SM
            if ev.type==pygame.MOUSEBUTTONDOWN and ev.button==1:
                if self.state==Game.SPA: self._click_active(ev.pos)
                elif self.state==Game.SFS:
                    mx,my=ev.pos
                    for i in range(3):
                        cx=80+i*195;cy=200
                        if cx<=mx<=cx+175 and cy<=my<=cy+300: self.fighter_sel=i;self.start_game();break
                elif self.state==Game.SUP:
                    mx,my=ev.pos
                    for i,u in enumerate(self.ucc):
                        bx=80+i*170;by=300
                        if bx<=mx<=bx+150 and by<=my<=by+180: self.ucs=i;self._apply_upgrade();break
                elif self.state in (Game.SGO,Game.SVI): self.state=Game.SM
        keys=pygame.key.get_pressed()
        if self.state==Game.SPA:
            if keys[pygame.K_q]: self.q_hold+=1
            else: self.q_hold=0
            if self.q_hold>=180: self.start_game()

    def update(self):
        self.mt+=1;self.stars.update();self.ps.update()
        self.floating=[f for f in self.floating if f.alive];[f.update() for f in self.floating]
        for sw in self.shockwaves: sw.update()
        self.shockwaves=[sw for sw in self.shockwaves if sw.alive]
        if self.state!=Game.SPA: return
        
        keys=pygame.key.get_pressed()
        if self.player.alive: 
            self.player.update(keys)
            # Shooting: check space bar
            if keys[pygame.K_SPACE]:
                self._do_shooting()
        elif not self.game_over:
            self.revive_timer+=1
            rtime=max(1,int(300*(0.65**self.player.revive_up)))
            if self.revive_timer>=rtime:
                self.player.alive=True;self.player.hp=self.player.max_hp
                self.player.x=WIDTH//2;self.player.y=HEIGHT-100
                self.player.invincible=120;self.revive_timer=0
        
        if self.base_obj and self.base_obj.hp<=0: self.game_over=True;self.state=Game.SGO;return
        if not self.player.alive and self.game_over: self.state=Game.SGO;return
        if self.combo_timer>0: self.combo_timer-=1
        else: self.combo=0
        
        # Update all enemies
        eb_new=[]
        for e in list(self.enemies):
            e.update(self.enemies)
            if isinstance(e,Boss):
                eb_new.extend(e.shoot(self.player))
                if e.should_summon()>0 and e._phase1_summon:
                    e._phase1_summon=False
                    cnt=e.should_summon()
                    for _ in range(cnt):
                        ne=Enemy('basic',e.x+random.randint(-50,50),e.y+30,self.wave)
                        self.enemies.append(ne)
                summon_interval=7 if e.phase==0 else 2
                if self.mt % (summon_interval*60)==0:
                    cnt=2 if e.phase==0 else 1
                    for _ in range(cnt):
                        ne=Enemy('basic',e.x+random.randint(-60,60),e.y+30,self.wave)
                        self.enemies.append(ne)
            else:
                eb=e.shoot(self.player)
                for b in eb: self.eb.append(b)
        for b in eb_new: self.eb.append(b)
        self.enemies=[e for e in self.enemies if e.alive]
        
        # Update bullets
        for b in self.pb: b.update(self.enemies)
        self.pb=[b for b in self.pb if b.alive]
        for b in self.eb: b.update(None)
        self.eb=[b for b in self.eb if b.alive]
        
        self._collisions()
        
        # Update base regen
        if self.base_obj: self.base_obj.update()
        # Wave progression: when all enemies dead, show upgrade
        alive_enemies=[e for e in self.enemies if e.alive]
        if not alive_enemies and self.wave_started:
            self.wave_started=False
            if self.wave>=self.max_wave: self.state=Game.SVI;return
            self._gen_upgrades()

    def _do_shooting(self):
        if not self.player or not self.player.alive: return
        if self.player.shoot_cd>0: return
        # 30 frames = 0.5 seconds initial interval
        self.player.shoot_cd=max(3,30-self.player.atk_speed)
        bx=self.player.x;by=self.player.y-self.player.h//2
        bc=getattr(self.player,'fighter_bullet_color',NEON_CYAN)
        b=Bullet(bx,by,0,-8,bc,9,1,True)
        if self.player.homing>0: b.homing=self.player.homing
        if self.player.big_bomb>0: b.explosive=True
        if self.player.freeze>0: b.freeze=self.player.freeze
        if self.player.knockback>0: b.knockback=self.player.knockback
        if self.player.bounce>0: b.bounce=True
        if self.player.fusion>0: b.fusion=self.player.fusion
        if self.player.vampire>0: b.vampire=self.player.vampire
        self.pb.append(b)
        if self.player.shield_shot == 1:
            # Lv1: -20度和+20度各发射2枚子弹(4发)，无主弹
            self.pb.pop()  # remove main bullet
            for ang_deg in [-20, 20]:
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 8; vy = -math.cos(ang) * 8
                for _ in range(2):
                    sb = Bullet(bx, by, vx, vy, bc, 9, 1, True)
                    sb.homing = self.player.homing
                    self.pb.append(sb)
        elif self.player.shield_shot >= 2:
            # Lv2: -20/0/+20度各1发(3发)，无主弹
            self.pb.pop()  # remove main bullet
            for ang_deg in [-20, 0, 20]:
                ang = math.radians(ang_deg)
                vx = math.sin(ang) * 8; vy = -math.cos(ang) * 8
                sb = Bullet(bx, by, vx, vy, bc, 9, 1, True)
                sb.homing = self.player.homing
                self.pb.append(sb)
        # Laser beam
        if self.player.laser > 0:
            self.player.laser_timer += 1
            interval = 480 if self.player.laser == 1 else 300  # 8s or 5s
            if self.player.laser_timer >= interval:
                self.player.laser_timer = 0
                laser_dmg = 2 if self.player.laser == 1 else 4
                # Create laser beam - a tall thin bullet
                lb = Bullet(bx, by - 20, 0, -15, (0, 255, 200), 6, laser_dmg, True)
                lb.laser = True; lb.pierce = True; lb.pierce_count = 9999
                self.pb.append(lb)
                self.ps.emit(bx, by - 10, 8, (0, 255, 200))
        if self.player.clone_timer>0:
            for cx,cy in self.player.clones:
                cb=Bullet(cx,by,0,-8,bc,9,1,True)
                cb.homing=self.player.homing
                self.pb.append(cb)

    def _collisions(self):
        if not self.player or not self.player.alive: return
        px,py=self.player.x,self.player.y
        # Enemy bullets vs player
        for b in list(self.eb):
            if not b.alive: continue
            if abs(b.x-px)<(b.size//2+self.player.w//2) and abs(b.y-py)<(b.size//2+self.player.h//2):
                if self.player.take_damage(1):
                    self.sound.play('hurt');self.ps.emit(px,py,8,NEON_RED)
                    self.floating.append(FloatingText(px,py-20,'-1',NEON_RED,22))
                b.alive=False;continue
            if self.base_obj:
                bx_,by_=self.base_obj.x,self.base_obj.y
                bw_,bh_=80,20
                if abs(b.x-bx_)<(b.size//2+bw_//2) and abs(b.y-by_)<(b.size//2+bh_//2):
                    b.alive=False
        # Player bullets vs enemies
        for b in list(self.pb):
            if not b.alive: continue
            hit_list=[]
            for e in self.enemies:
                if not e.alive: continue
                if isinstance(e,Boss) and e.invincible>0: continue
                if isinstance(e,Enemy) and e.ghost_phase: continue
                ew=e.w if not isinstance(e,Boss) else e.size
                eh=e.h if not isinstance(e,Boss) else e.size
                if abs(b.x-e.x)<(b.size//2+ew//2) and abs(b.y-e.y)<(b.size//2+eh//2):
                    hit_list.append(e)
            for e in hit_list:
                if not b.alive: break
                e.take_damage(b.damage)
                self.sound.play('hit');self.ps.emit(e.x,e.y,5,NEON_ORANGE)
                if b.freeze>0:
                    freeze_dur=90 if b.freeze==1 else 180
                    e.freeze_timer=max(getattr(e,'freeze_timer',0),freeze_dur)
                if b.knockback>0 and not isinstance(e,Boss):
                    kb = 25 if b.knockback == 1 else 50
                    e.y -= kb  # push enemy upward
                    e.x += random.uniform(-10, 10)  # slight horizontal spread
                if b.explosive:
                    max_r=35
                    sw=Shockwave(b.x,b.y,max_r,NEON_ORANGE,max(1,b.damage//2),damage=b.damage)
                    self.shockwaves.append(sw)
                if b.vampire>0 and not e.alive:
                    self.player.hp=min(self.player.max_hp,self.player.hp+b.vampire)
                if not e.alive:
                    self.combo+=1;self.combo_timer=120
                    if self.combo>self.max_combo: self.max_combo=self.combo
                    self.floating.append(FloatingText(e.x,e.y-15,'+1',NEON_GREEN))
                    if e.etype=='splitter':
                        for _ in range(2):
                            ne=Enemy('basic',e.x+random.randint(-20,20),e.y,self.wave)
                            ne.hp=1;self.enemies.append(ne)
                    elif e.etype=='swarm':
                        for _ in range(3):
                            ne=Enemy('basic',e.x+random.randint(-25,25),e.y,self.wave)
                            ne.hp=1;self.enemies.append(ne)
                # Pierce handling
                if b.pierce:
                    b.pierce_count -= 1
                    if b.pierce_count <= 0: b.pierce = False
                else:
                    b.alive = False
                # Bounce: spawn directional bullets on hit
                if getattr(b, 'bounce', False) and not b.alive:
                    bounce_lv = self.player.bounce if self.player else 1
                    count = 8 if bounce_lv >= 2 else 4
                    half_dmg = max(1, b.damage // 2)
                    for i2 in range(count):
                        angle = i2 * (360 / count)
                        rad = math.radians(angle)
                        nvx = math.cos(rad) * 6; nvy = math.sin(rad) * 6
                        nb = Bullet(e.x, e.y, nvx, nvy, NEON_CYAN, 9, half_dmg, True)
                        nb.bounce = False
                        if self.player and self.player.homing > 0: nb.homing = self.player.homing
                        self.pb.append(nb)
                # Fusion: split bullets on hit
                if getattr(b, 'fusion', 0) > 0:
                    fusion_lv = b.fusion
                    if fusion_lv >= 2:
                        split_dmg = b.damage; angles = [-30, -10, 10, 30]
                    else:
                        split_dmg = max(1, int(b.damage * 1.5)); angles = [-20, 20]
                    for ang_deg in angles:
                        rad = math.radians(ang_deg)
                        nvx = math.sin(rad) * 7; nvy = -math.cos(rad) * 7
                        nb = Bullet(e.x, e.y, nvx, nvy, (0, 255, 150), 9, split_dmg, True)
                        nb.pierce = True; nb.pierce_count = 9999
                        nb.fusion = fusion_lv
                        if self.player and self.player.homing > 0: nb.homing = self.player.homing
                        self.pb.append(nb)
        # Shockwaves vs enemies
        for sw in self.shockwaves:
            for e in self.enemies:
                if not e.alive: continue
                if sw.hit_test(e.x,e.y,e.w,e.h):
                    dmg=max(1,sw.damage);e.take_damage(dmg)
        # Player bullets vs enemy bullets
        for b in list(self.pb):
            if not b.alive: continue
            for eb in list(self.eb):
                if not eb.alive: continue
                if abs(b.x-eb.x)<(b.size//2+eb.size//2) and abs(b.y-eb.y)<(b.size//2+eb.size//2):
                    if b.pierce and b.pierce_count>0:
                        b.pierce_count-=1;eb.alive=False
                    elif b.bounce: eb.alive=False
                    else: b.alive=False;eb.alive=False
                    self.ps.emit(b.x,b.y,4,WHITE);break
        # Enemies vs player and base
        for e in self.enemies:
            if not e.alive: continue
            if isinstance(e,Boss): continue
            if e.ghost_phase: continue
            if abs(e.x-px)<(e.w//2+self.player.w//2) and abs(e.y-py)<(e.h//2+self.player.h//2):
                if self.player.take_damage(e.contact_dmg):
                    self.sound.play('hurt')
                dx=e.x-px;dy=e.y-py;l=math.hypot(dx,dy)
                if l>0: e.x+=dx/l*80;e.y+=dy/l*80
            if self.base_obj and self.base_obj.alive:
                base_top = self.base_obj.y - self.base_obj.h // 2
                if abs(e.x - self.base_obj.x) < (e.w // 2 + self.base_obj.w // 2) and abs(e.y - self.base_obj.y) < (e.h // 2 + self.base_obj.h // 2):
                    self.base_obj.take_damage(2)
                    e.take_damage(1)
                    self.ps.emit(e.x, e.y, 5, NEON_ORANGE)
                    # Knock enemy up 200px
                    dy = e.y - self.base_obj.y; dx = e.x - self.base_obj.x
                    l = math.hypot(dx, dy)
                    if l > 0: e.y += dy / l * 200; e.x += dx / l * 200
                    else: e.y -= 200
                    if self.base_obj.hp <= 0: self.game_over = True; self.state = Game.SGO; return

    def _gen_upgrades(self):
        pool=[]
        for uid,u in UPGRADE_POOL.items():
            cat=u.get('category','basic')
            cnt=self.upgrade_counts.get(uid,0)
            if cat=='basic': pool.append((uid,u))
            elif cat=='passive':
                if uid == 'bounce':
                    # Bounce only appears when pierce is maxed (Lv2)
                    pierce_lv = self.upgrade_counts.get('穿透', 0)
                    if pierce_lv >= 2:
                        if cnt==0: pool.append((uid,u))
                        elif cnt>=1 and random.random()<0.30: pool.append((uid,u))
                elif uid == 'fusion':
                    # Fusion only appears when pierce is maxed (Lv2)
                    pierce_lv = self.upgrade_counts.get('穿透', 0)
                    if pierce_lv >= 2:
                        if cnt==0: pool.append((uid,u))
                        elif cnt>=1 and random.random()<0.30: pool.append((uid,u))
                else:
                    if cnt==0: pool.append((uid,u))
                    elif cnt>=1 and random.random()<0.30: pool.append((uid,u))
            elif cat=='active':
                if cnt==0 and random.random()<0.10: pool.append((uid,u))
        if not pool: pool=[(uid,u) for uid,u in UPGRADE_POOL.items() if u.get('category')=='basic']
        random.shuffle(pool)
        self.ucc=[u for _,u in pool[:3]];self.ucs=0;self.state=Game.SUP

    def _apply_upgrade(self):
        if not self.ucc or self.ucs>=len(self.ucc): return
        u=self.ucc[self.ucs];uname=u['name']
        self.upgrade_counts[uname]=self.upgrade_counts.get(uname,0)+1
        cat=u.get('category','basic')
        if cat=='basic':
            if '攻击速度' in uname or '攻速' in uname: self.player.atk_speed+=1
            elif '复活' in uname: self.player.revive_up+=1
            elif '玩家血量' in uname: self.player.max_hp+=1;self.player.hp+=1
            elif '玩家回血速' in uname: self.player.regen_speed+=1
            elif '玩家回血量' in uname: self.player.regen_amount+=1
            elif '子弹' in uname or '大' in uname: pass
            elif '基地血量' in uname: self.base_obj.max_hp+=5;self.base_obj.hp=min(self.base_obj.max_hp,self.base_obj.hp+5)
            elif '基地回血速' in uname: self.base_obj.regen_speed+=1
            elif '基地回血量' in uname: self.base_obj.regen_amount+=1

        elif cat=='passive':
            if '穿透' in uname: self.player.pierce=min(2,self.player.pierce+1)
            elif '追踪' in uname or '跟踪' in uname: self.player.homing=min(2,self.player.homing+1)
            elif '弹幕' in uname: self.player.shield_shot=min(2,self.player.shield_shot+1)
            elif '爆炸' in uname: self.player.big_bomb=min(2,self.player.big_bomb+1)
            elif '激光' in uname: self.player.laser=min(2,self.player.laser+1)
            elif '吸血' in uname: self.player.vampire=min(2,self.player.vampire+1)
            elif '冰冻' in uname or '冷冻' in uname: self.player.freeze=min(2,self.player.freeze+1)
            elif '击退' in uname: self.player.knockback=min(2,self.player.knockback+1)
            elif '弹弹' in uname: self.player.bounce=min(2,self.player.bounce+1)
            elif '核聚' in uname: self.player.fusion=min(2,self.player.fusion+1)
        elif cat=='active':
            uid_key=None
            for k,v in UPGRADE_POOL.items():
                if v.get('name')==uname: uid_key=k;break
            if uid_key and uid_key not in self.player.active_skills:
                self.player.active_skills[uid_key]=1;self.player.active_cds[uid_key]=0
        self.sound.play('upgrade')
        self.ucc=[];self.ucs=0;self.state=Game.SPA
        self.wave+=1;self._spawn_wave()

    def _click_active(self,pos):
        if not self.player or not self.player.alive: return
        mx,my=pos;skills=[k for k,v in self.player.active_skills.items() if v>0]
        if not skills: return
        bw=50;gap=5;total=len(skills)*(bw+gap)-gap
        sx=WIDTH//2-total//2;sy=HEIGHT-45
        for i,sk in enumerate(skills):
            bx=sx+i*(bw+gap)
            if bx<=mx<=bx+bw and sy<=my<=sy+bw: self._activate(sk);break

    def _activate(self,sk):
        if self.player.active_cds.get(sk,0)>0: return
        cd_map={'a_shield':1200,'a_bomb':1800,'a_slow':1500,'a_clone':1200,
                'a_beam':900,'a_barrage':1500,'a_dash':480,'a_magnet':1200,
                'a_drone':1200,'a_heal':720,'a_barrage_scatter':1200}
        self.player.active_cds[sk]=cd_map.get(sk,900)
        if sk=='a_shield': self.player.invincible=180
        elif sk=='a_bomb':
            for e in self.enemies:
                if e.alive and not isinstance(e,Boss): e.alive=False;self.ps.emit(e.x,e.y,8,NEON_ORANGE)
            self.eb.clear();self.sound.play('explosion')
        elif sk=='a_slow':
            for e in self.enemies:
                if e.alive: e.freeze_timer=max(getattr(e,'freeze_timer',0),240)
        elif sk=='a_clone':
            self.player.clone_timer=300
            self.player.clones=[(self.player.x-30,self.player.y),(self.player.x+30,self.player.y)]
        elif sk=='a_beam':
            for e in self.enemies:
                if e.alive and abs(e.x-self.player.x)<60: e.take_damage(10)
        elif sk=='a_barrage':
            for i in range(16):
                ang=math.radians(i*22.5)
                b=Bullet(self.player.x,self.player.y,math.sin(ang)*8,-math.cos(ang)*8,NEON_CYAN,9,1,True)
                self.pb.append(b)
        elif sk=='a_dash':
            mx,my=pygame.mouse.get_pos()
            self.player.x=max(12,min(WIDTH-12,mx));self.player.y=max(60,min(HEIGHT-58,my))
            self.player.invincible=30
        elif sk=='a_magnet':
            for b in self.eb:
                if b.alive:
                    dx=self.player.x-b.x;dy=self.player.y-b.y;l=math.hypot(dx,dy)
                    if l>0: b.vx+=dx/l*2;b.vy+=dy/l*2
        elif sk=='a_drone':
            self.player.clone_timer=480
            self.player.clones=[(self.player.x-40,self.player.y-20),(self.player.x+40,self.player.y-20)]
        elif sk=='a_heal': self.player.hp=self.player.max_hp
        elif sk=='a_barrage_scatter':
            for i in range(10):
                angle = math.radians(-45 + i * 10)
                vx = math.sin(angle) * 8; vy = -math.cos(angle) * 8
                b = Bullet(self.player.x, self.player.y - 15, vx, vy, NEON_CYAN, 9, 1, True)
                if self.player.homing > 0: b.homing = self.player.homing
                self.pb.append(b)

    def draw(self):
        self.screen.fill(DARK_BG);self.stars.draw(self.screen)
        if self.state==Game.SM: self._draw_menu()
        elif self.state==Game.SFS: self._draw_select()
        elif self.state==Game.SPA: self._draw_play()
        elif self.state==Game.SPS: self._draw_play();self._draw_pause()
        elif self.state==Game.SUP: self._draw_play();self._draw_upgrade()
        elif self.state==Game.SGO: self._draw_gameover()
        elif self.state==Game.SVI: self._draw_victory()
        pygame.display.flip()

    def _draw_menu(self):
        t=self.fl.render('像素之翼',True,NEON_CYAN)
        self.screen.blit(t,(WIDTH//2-t.get_width()//2,200))
        st=self.fs.render('Pixel Wings',True,NEON_BLUE)
        self.screen.blit(st,(WIDTH//2-st.get_width()//2,250))
        draw_pixel_art(self.screen,PLAYER_SHIP,WIDTH//2,320,3,{1:NEON_CYAN,2:NEON_BLUE,3:WHITE})
        if self.mt%60<45:
            h=self.fm.render('按 ENTER 选择战机',True,WHITE)
            self.screen.blit(h,(WIDTH//2-h.get_width()//2,400))
        inf=self.ft.render('WASD/方向键移动 空格射击 Q长按3秒重置',True,GRAY)
        self.screen.blit(inf,(WIDTH//2-inf.get_width()//2,500))


    def _draw_select(self):
        t=self.fl.render('\u9009\u62e9\u4f60\u7684\u6218\u673a',True,NEON_CYAN)
        self.screen.blit(t,(WIDTH//2-t.get_width()//2,80))
        st=self.fs.render('Choose Your Fighter',True,NEON_BLUE)
        self.screen.blit(st,(WIDTH//2-st.get_width()//2,130))
        for i,ft in enumerate(FIGHTERS):
            cx=80+i*195;cy=200;sel=(i==self.fighter_sel)
            bg=(30,30,60) if sel else (20,20,35)
            pygame.draw.rect(self.screen,bg,(cx,cy,175,300),border_radius=10)
            border_color=NEON_CYAN if sel else GRAY
            pygame.draw.rect(self.screen,border_color,(cx,cy,175,300),3,border_radius=10)
            draw_pixel_art(self.screen,ft['ship'],cx+87,cy+55,4,ft['color_map'])
            nm=self.fs.render(ft['name'],True,WHITE)
            self.screen.blit(nm,(cx+87-nm.get_width()//2,cy+115))
            sub=self.ft.render(ft['subtitle'],True,GRAY)
            self.screen.blit(sub,(cx+87-sub.get_width()//2,cy+140))
            dt=self.ft.render(ft['desc'],True,ft['color_map'].get(1,WHITE))
            self.screen.blit(dt,(cx+87-dt.get_width()//2,cy+170))
            d1=self.ft.render(ft['detail'],True,NEON_YELLOW)
            self.screen.blit(d1,(cx+87-d1.get_width()//2,cy+195))
            d2=self.ft.render(ft['detail2'],True,NEON_GREEN)
            self.screen.blit(d2,(cx+87-d2.get_width()//2,cy+218))
            hp_txt=self.ft.render('HP:{} SPD:{}'.format(ft['hp'],ft['speed']),True,GRAY)
            self.screen.blit(hp_txt,(cx+87-hp_txt.get_width()//2,cy+245))
        if self.mt%60<45:
            h=self.fm.render('<-> \u9009\u62e9\u6218\u673a  ENTER \u786e\u8ba4  ESC \u8fd4\u56de',True,WHITE)
            self.screen.blit(h,(WIDTH//2-h.get_width()//2,540))

    def _draw_play(self):
        if self.base_obj: self.base_obj.draw(self.screen)
        for e in self.enemies: e.draw(self.screen)
        for b in self.pb: b.draw(self.screen)
        for b in self.eb: b.draw(self.screen)
        for sw in self.shockwaves: sw.draw(self.screen)
        if self.player: self.player.draw(self.screen)
        self.ps.draw(self.screen)
        for f in self.floating: f.draw(self.screen)
        self._draw_hud();self._draw_active_skills()

    def _draw_hud(self):
        if not self.player: return
        bw=150;bh=12;bx=10;by=10
        pygame.draw.rect(self.screen,DARK_GRAY,(bx,by,bw,bh))
        ratio=max(0,self.player.hp/self.player.max_hp)
        c=NEON_GREEN if ratio>0.5 else NEON_YELLOW if ratio>0.25 else NEON_RED
        pygame.draw.rect(self.screen,c,(bx,by,int(bw*ratio),bh))
        t=self.ft.render(f'HP {self.player.hp}/{self.player.max_hp}',True,WHITE)
        self.screen.blit(t,(bx,by+bh+2))
        wt=self.ft.render(f'波次: {min(self.wave,self.max_wave)}/{self.max_wave}',True,NEON_CYAN)
        self.screen.blit(wt,(WIDTH//2-wt.get_width()//2,10))
        if self.combo>1:
            ct=self.ft.render(f'连击 x{self.combo}',True,NEON_YELLOW)
            self.screen.blit(ct,(WIDTH-120,10))
        if not self.player.alive and not self.game_over:
            rtime=max(1,int(300*(0.65**self.player.revive_up)))
            sec=max(0,(rtime-self.revive_timer)//FPS+1)
            rt=self.fl.render(f'{sec}秒后复活',True,NEON_RED)
            self.screen.blit(rt,(WIDTH//2-rt.get_width()//2,HEIGHT//2))

    def _draw_active_skills(self):
        if not self.player: return
        skills=[(k,v) for k,v in self.player.active_skills.items() if v>0]
        if not skills: return
        bw=50;gap=5;total=len(skills)*(bw+gap)-gap
        sx=WIDTH//2-total//2;sy=HEIGHT-45
        icons={'a_shield':'盾','a_bomb':'爆','a_slow':'缓','a_clone':'分',
               'a_beam':'激','a_dash':'闪','a_magnet':'引','a_drone':'僚',
               'a_heal':'愈','a_barrage':'弹','a_barrage_scatter':'扇'}
        for i,(sk,lv) in enumerate(skills):
            bx=sx+i*(bw+gap);cd=self.player.active_cds.get(sk,0)
            bg=DARK_GRAY if cd>0 else NEON_BLUE
            pygame.draw.rect(self.screen,bg,(bx,sy,bw,bw),border_radius=5)
            pygame.draw.rect(self.screen,WHITE if cd>0 else NEON_CYAN,(bx,sy,bw,bw),2,border_radius=5)
            icon=icons.get(sk,'?')
            try:
                f=pygame.font.Font(FONT_PATH,18);t=f.render(icon,True,WHITE)
                self.screen.blit(t,(bx+bw//2-t.get_width()//2,sy+8))
            except: pass
            if cd>0:
                sec=max(1,cd//FPS)
                ct=self.ft.render(str(sec),True,NEON_YELLOW)
                self.screen.blit(ct,(bx+bw//2-ct.get_width()//2,sy+bw-16))

    def _draw_pause(self):
        ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA);ov.fill((0,0,0,150));self.screen.blit(ov,(0,0))
        t=self.fl.render('暂停',True,WHITE);self.screen.blit(t,(WIDTH//2-t.get_width()//2,HEIGHT//2-30))
        h=self.fs.render('ESC 继续',True,GRAY);self.screen.blit(h,(WIDTH//2-h.get_width()//2,HEIGHT//2+30))

    def _draw_upgrade(self):
        ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA);ov.fill((0,0,0,180));self.screen.blit(ov,(0,0))
        t=self.fl.render('选择加成',True,NEON_YELLOW);self.screen.blit(t,(WIDTH//2-t.get_width()//2,100))
        wt=self.fs.render(f'第{self.wave-1}波完成',True,NEON_CYAN)
        self.screen.blit(wt,(WIDTH//2-wt.get_width()//2,160))
        if not self.ucc: return
        for i,u in enumerate(self.ucc):
            bx=80+i*170;by=300;sel=(i==self.ucs);bg=NEON_BLUE if sel else DARK_GRAY
            pygame.draw.rect(self.screen,bg,(bx,by,150,180),border_radius=10)
            pygame.draw.rect(self.screen,WHITE if sel else GRAY,(bx,by,150,180),3,border_radius=10)
            nt=self.fs.render(u.get('name',''),True,WHITE)
            self.screen.blit(nt,(bx+75-nt.get_width()//2,by+20))
            desc=u.get('desc','');lines=[desc[j:j+12] for j in range(0,len(desc),12)]
            for li,line in enumerate(lines):
                dt=self.ft.render(line,True,GRAY)
                self.screen.blit(dt,(bx+75-dt.get_width()//2,by+55+li*18))
            cnt=self.upgrade_counts.get(u.get('name',''),0)
            cat=u.get('category','basic')
            if cat=='passive': lvtxt=f'Lv{cnt}/2'
            elif cat=='active': lvtxt='已获得' if cnt>0 else '未获得'
            else: lvtxt=f'已升级{cnt}次 [无限]'
            ct=self.ft.render(lvtxt,True,NEON_YELLOW)
            self.screen.blit(ct,(bx+75-ct.get_width()//2,by+150))
        if self.mt%60<45:
            ht=self.ft.render('<-> 选择  ENTER/点击 确认',True,GRAY)
            self.screen.blit(ht,(WIDTH//2-ht.get_width()//2,520))

    def _draw_gameover(self):
        ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA);ov.fill((0,0,0,150));self.screen.blit(ov,(0,0))
        t=self.fl.render('游戏结束',True,NEON_RED);self.screen.blit(t,(WIDTH//2-t.get_width()//2,HEIGHT//2-80))
        ws=self.fs.render(f'到达波次: {min(self.wave,self.max_wave)}/{self.max_wave}',True,NEON_CYAN)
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
                f.write(f'Error: {e}\n');traceback.print_exc(file=f)
            print(f'Error: {e}');traceback.print_exc()
        finally: pygame.quit();sys.exit()

def main():
    try: g=Game();g.run()
    except Exception as e:
        print(f'Error: {e}');import traceback;traceback.print_exc();pygame.quit();sys.exit(1)
if __name__=='__main__': main()
