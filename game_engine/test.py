import pygame, sys, random, math
from array import array

pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()
try:
    pygame.mixer.init()
    AUDIO_OK = True
except Exception:
    AUDIO_OK = False

# ================= CONFIG =================
WIDTH, HEIGHT = 900, 500
FPS = 60
GROUND_Y = 420
WORLD_WIDTH = 5200

GRAVITY = 0.9
JUMP_VEL = -15

BASE_PLAYER_SPEED = 5

BULLET_SPEED = 10
ENEMY_BULLET_SPEED = 6
BOSS_BULLET_SPEED = 7

PLAYER_MAX_HP = 3
PLAYER_SHOT_COOLDOWN_MS = 180

# Enemy AI
ENEMY_PATROL_SPEED = 2.0
ENEMY_FLEE_SPEED = 2.7
ENEMY_AGGRO_RANGE = 520
ENEMY_FLEE_RANGE = 170
ENEMY_SHOOT_RANGE = 620
ENEMY_PEEK_TIME_MS = 260
ENEMY_PEEK_INTERVAL_MS = 1100

# Effects
SHAKE_FRAMES_ON_HIT = 12
SHAKE_INTENSITY = 6
FLASH_DECAY = 25

# ================= COLORS =================
SKY = (190, 220, 255)
SKY_DARK = (165, 205, 245)

GROUND = (55, 110, 55)
GROUND_DARK = (35, 85, 35)
GROUND_LINE = (30, 70, 30)

MOUNTAIN = (120, 150, 170)
MOUNTAIN_DARK = (105, 130, 150)
CLOUD = (245, 245, 245)

PLAYER_C = (80, 90, 200)
ENEMY_C = (170, 70, 170)
BOSS_C = (120, 40, 140)
BARRIER_C = (140, 100, 55)

BULLET_C = (255, 220, 120)
ENEMY_BULLET_C = (200, 120, 120)
BOSS_BULLET_C = (255, 80, 160)

COIN_C = (255, 230, 120)
PICKUP_HP_C = (220, 70, 70)
PICKUP_SHIELD_C = (70, 170, 240)
PICKUP_SPEED_C = (80, 220, 120)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 60, 60)
GRAY = (70, 70, 70)

# ================= DISPLAY =================
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Runner – Graphics Upgrade")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 18)
font_big = pygame.font.SysFont("consolas", 44)
font_mid = pygame.font.SysFont("consolas", 24)

# ================= AUDIO (tones) =================
def make_tone(freq=440, dur_ms=120, volume=0.35, sr=44100):
    if not AUDIO_OK:
        return None
    n = int(sr * dur_ms / 1000.0)
    buf = array("h")
    amp = int(32767 * max(0.0, min(1.0, volume)))
    for i in range(n):
        t = i / sr
        s = int(amp * math.sin(2 * math.pi * freq * t))
        buf.append(s)
    return pygame.mixer.Sound(buffer=buf.tobytes())

def make_ambient_loop(dur_ms=5200, volume=0.10, sr=44100):
    if not AUDIO_OK:
        return None
    n = int(sr * dur_ms / 1000.0)
    buf = array("h")
    amp = int(32767 * max(0.0, min(1.0, volume)))
    f1, f2 = 110, 165
    for i in range(n):
        t = i / sr
        s = (math.sin(2 * math.pi * f1 * t) + 0.7 * math.sin(2 * math.pi * f2 * t)) / 1.7
        buf.append(int(amp * s))
    return pygame.mixer.Sound(buffer=buf.tobytes())

SND_JUMP = make_tone(660, 90, 0.35)
SND_SHOOT = make_tone(920, 60, 0.30)
SND_HIT = make_tone(220, 120, 0.35)
SND_ENEMY_SHOOT = make_tone(520, 70, 0.25)
SND_BOSS_SHOOT = make_tone(420, 90, 0.32)
SND_COIN = make_tone(1050, 70, 0.28)
SND_PICKUP = make_tone(780, 110, 0.30)
SND_WIN = make_tone(880, 220, 0.35)
SND_AMBIENT = make_ambient_loop(5200, 0.10)

def play(sound):
    if AUDIO_OK and sound is not None:
        sound.play()

def start_ambient():
    if AUDIO_OK and SND_AMBIENT is not None:
        try:
            ch = pygame.mixer.Channel(0)
            ch.set_volume(0.35)
            ch.play(SND_AMBIENT, loops=-1)
        except Exception:
            pass

def stop_ambient():
    if AUDIO_OK:
        try:
            pygame.mixer.Channel(0).stop()
        except Exception:
            pass

# ================= HELPERS =================
def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def world_to_screen_x(x, cam_x, shake_x):
    return int(x - cam_x + shake_x)

# ================= GRAPHICS LAYERS (vignette/fog) =================
_vignette = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
_fog = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

def build_vignette():
    _vignette.fill((0, 0, 0, 0))
    cx, cy = WIDTH / 2, HEIGHT / 2
    maxd = math.hypot(cx, cy)
    for y in range(0, HEIGHT, 2):
        for x in range(0, WIDTH, 2):
            d = math.hypot(x - cx, y - cy) / maxd
            a = int(clamp((d ** 2.0) * 170, 0, 170))
            _vignette.fill((0, 0, 0, a), rect=pygame.Rect(x, y, 2, 2))

def build_fog():
    _fog.fill((0, 0, 0, 0))
    # fog stronger near horizon
    for y in range(0, GROUND_Y):
        t = y / max(1, GROUND_Y)
        a = int(40 + 85 * (1 - t) ** 1.2)  # thicker at top
        pygame.draw.line(_fog, (235, 245, 255, a), (0, y), (WIDTH, y))

build_vignette()
build_fog()

# ================= PARALLAX BACKGROUND =================
def draw_sky():
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = SKY[0] + t * (SKY_DARK[0] - SKY[0])
        g = SKY[1] + t * (SKY_DARK[1] - SKY[1])
        b = SKY[2] + t * (SKY_DARK[2] - SKY[2])
        pygame.draw.line(screen, (int(r), int(g), int(b)), (0, y), (WIDTH, y))

def draw_mountains(cam_x, shake_x):
    off = cam_x * 0.15
    for i in range(-2, 10):
        x = i * 520 - (off % 520)
        pygame.draw.polygon(
            screen, MOUNTAIN,
            [(x + shake_x, 365), (x + 260 + shake_x, 210), (x + 520 + shake_x, 365)]
        )

    off2 = cam_x * 0.22
    for i in range(-2, 10):
        x = i * 600 - (off2 % 600)
        pygame.draw.polygon(
            screen, MOUNTAIN_DARK,
            [(x + shake_x, 390), (x + 300 + shake_x, 245), (x + 600 + shake_x, 390)]
        )

def draw_clouds(cam_x, shake_x):
    off = cam_x * 0.35
    for i in range(-2, 12):
        x = i * 320 - (off % 320)
        pygame.draw.ellipse(screen, CLOUD, (x + shake_x, 70, 120, 40))
        pygame.draw.ellipse(screen, CLOUD, (x + 38 + shake_x, 52, 100, 35))

def draw_ground(shake_x, cam_x):
    # ground gradient
    for y in range(GROUND_Y, HEIGHT):
        t = (y - GROUND_Y) / (HEIGHT - GROUND_Y)
        r = GROUND[0] + t * (GROUND_DARK[0] - GROUND[0])
        g = GROUND[1] + t * (GROUND_DARK[1] - GROUND[1])
        b = GROUND[2] + t * (GROUND_DARK[2] - GROUND[2])
        pygame.draw.line(screen, (int(r), int(g), int(b)), (0 + shake_x, y), (WIDTH + shake_x, y))
    pygame.draw.line(screen, GROUND_LINE, (0 + shake_x, GROUND_Y), (WIDTH + shake_x, GROUND_Y), 3)

    # simple ground texture: grass strokes + small pebbles (screen-space but moves subtly)
    seed = int(cam_x // 40)
    rnd = random.Random(seed)
    for _ in range(55):
        x = rnd.randrange(0, WIDTH)
        y = rnd.randrange(GROUND_Y + 5, HEIGHT - 8)
        h = rnd.randrange(4, 10)
        pygame.draw.line(screen, (40, 90, 40), (x + shake_x, y), (x + shake_x, y - h), 1)
    for _ in range(20):
        x = rnd.randrange(0, WIDTH)
        y = rnd.randrange(GROUND_Y + 10, HEIGHT - 5)
        pygame.draw.circle(screen, (30, 60, 30), (x + shake_x, y), rnd.randrange(1, 3))

# ================= PARTICLES =================
class Particle:
    def __init__(self, x, y, vx, vy, life, size, color, gravity=0.0):
        self.x, self.y = float(x), float(y)
        self.vx, self.vy = float(vx), float(vy)
        self.life = life
        self.size = size
        self.color = color
        self.gravity = gravity

    def update(self):
        self.vy += self.gravity
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, cam_x, shake_x):
        if self.life <= 0:
            return
        a = int(clamp(self.life * 10, 0, 180))
        s = pygame.Surface((self.size*2, self.size*2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color, a), (self.size, self.size), self.size)
        screen.blit(s, (world_to_screen_x(self.x, cam_x, shake_x) - self.size, int(self.y) - self.size))

# ================= ENTITIES =================
class Player:
    def __init__(self):
        self.rect = pygame.Rect(150, GROUND_Y - 60, 42, 60)
        self.vel_y = 0
        self.jumps = 2
        self.hp = PLAYER_MAX_HP
        self.invuln = 0
        self.shield_ms = 0
        self.speed_ms = 0
        self.last_shot = 0

        self.was_on_ground = True

    def current_speed(self):
        return BASE_PLAYER_SPEED + (2 if self.speed_ms > 0 else 0)

    def update(self, barriers, dt_ms, particles):
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] - keys[pygame.K_a]) * self.current_speed()

        # Horizontal collision
        self.rect.x += dx
        for b in barriers:
            if self.rect.colliderect(b):
                if dx > 0: self.rect.right = b.left
                elif dx < 0: self.rect.left = b.right

        # Gravity
        self.vel_y += GRAVITY
        self.rect.y += self.vel_y

        on_ground = False

        # Ground collision
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.vel_y = 0
            self.jumps = 2
            on_ground = True

        # Barrier top collision
        for b in barriers:
            if self.rect.colliderect(b) and self.vel_y > 0:
                self.rect.bottom = b.top
                self.vel_y = 0
                self.jumps = 2
                on_ground = True

        # Landing dust
        if on_ground and not self.was_on_ground:
            for _ in range(10):
                particles.append(Particle(self.rect.centerx + random.randint(-12, 12),
                                          self.rect.bottom,
                                          random.uniform(-1.5, 1.5),
                                          random.uniform(-2.0, -0.2),
                                          life=random.randint(12, 18),
                                          size=random.randint(2, 4),
                                          color=(240, 255, 240),
                                          gravity=0.15))
        self.was_on_ground = on_ground

        # Timers
        if self.invuln > 0:
            self.invuln -= 1
        if self.shield_ms > 0:
            self.shield_ms = max(0, self.shield_ms - dt_ms)
        if self.speed_ms > 0:
            self.speed_ms = max(0, self.speed_ms - dt_ms)

    def jump(self, particles):
        if self.jumps > 0:
            self.vel_y = JUMP_VEL
            self.jumps -= 1
            play(SND_JUMP)
            # jump dust
            for _ in range(8):
                particles.append(Particle(self.rect.centerx + random.randint(-10, 10),
                                          self.rect.bottom - 2,
                                          random.uniform(-1.2, 1.2),
                                          random.uniform(-2.2, -0.4),
                                          life=random.randint(10, 16),
                                          size=random.randint(2, 3),
                                          color=(240, 255, 240),
                                          gravity=0.12))

    def can_shoot(self, now):
        return now - self.last_shot >= PLAYER_SHOT_COOLDOWN_MS

    def mark_shot(self, now):
        self.last_shot = now

    def damage(self):
        if self.shield_ms > 0:
            return False
        if self.invuln == 0:
            self.hp -= 1
            self.invuln = 40
            return True
        return False

    def draw_shadow(self, cam_x, shake_x):
        # simple ellipse shadow on ground level under player
        ground = min(GROUND_Y, self.rect.bottom + 40)
        w = int(34)
        h = int(10)
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.ellipse(s, (0, 0, 0, 90), (0, 0, w, h))
        screen.blit(s, (world_to_screen_x(self.rect.centerx, cam_x, shake_x) - w//2, ground - h//2))

    def draw(self, cam_x, shake_x):
        self.draw_shadow(cam_x, shake_x)
        x = world_to_screen_x(self.rect.x, cam_x, shake_x)
        color = PLAYER_C if self.invuln % 10 < 5 else (150, 150, 255)
        pygame.draw.rect(screen, color, (x, self.rect.y, self.rect.w, self.rect.h), border_radius=10)

        if self.shield_ms > 0:
            pygame.draw.rect(screen, PICKUP_SHIELD_C, (x - 3, self.rect.y - 3, self.rect.w + 6, self.rect.h + 6), 2, border_radius=12)

class Enemy:
    def __init__(self, x):
        self.rect = pygame.Rect(x, 350, 50, 50)
        self.hp = 3
        self.patrol_min = clamp(x - 160, 0, WORLD_WIDTH - 60)
        self.patrol_max = clamp(x + 160, 0, WORLD_WIDTH - 60)
        self.dir = random.choice([-1, 1])
        self.last_shot = 0
        self.delay = random.randint(850, 1350)
        self.peek_until = 0
        self.next_peek = 0
        self.cover_x = None

    def draw_shadow(self, cam_x, shake_x):
        ground = GROUND_Y
        w = 36
        h = 10
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.ellipse(s, (0, 0, 0, 85), (0, 0, w, h))
        screen.blit(s, (world_to_screen_x(self.rect.centerx, cam_x, shake_x) - w//2, ground - h//2))

    def draw(self, cam_x, shake_x):
        self.draw_shadow(cam_x, shake_x)
        pygame.draw.circle(screen, ENEMY_C,
                           (world_to_screen_x(self.rect.centerx, cam_x, shake_x), self.rect.centery), 25)

class Boss:
    def __init__(self, x):
        self.rect = pygame.Rect(x, 260, 160, 160)
        self.max_hp = 24
        self.hp = self.max_hp
        self.last_shot = 0
        self.vy = 0.0

    def hp_frac(self):
        return self.hp / self.max_hp

    def draw_shadow(self, cam_x, shake_x):
        ground = GROUND_Y
        w = 90
        h = 16
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.ellipse(s, (0, 0, 0, 95), (0, 0, w, h))
        screen.blit(s, (world_to_screen_x(self.rect.centerx, cam_x, shake_x) - w//2, ground - h//2))

    def draw(self, cam_x, shake_x):
        self.draw_shadow(cam_x, shake_x)
        x = world_to_screen_x(self.rect.x, cam_x, shake_x)
        pygame.draw.rect(screen, BOSS_C, (x, self.rect.y, self.rect.w, self.rect.h), border_radius=16)

        bar_w = 200
        bar_x = WIDTH - bar_w - 20
        bar_y = 20
        pygame.draw.rect(screen, (20, 20, 20), (bar_x - 4, bar_y - 4, bar_w + 8, 22), border_radius=10)
        pygame.draw.rect(screen, GRAY, (bar_x, bar_y, bar_w, 14), border_radius=8)
        pygame.draw.rect(screen, (255, 80, 140), (bar_x, bar_y, int(bar_w * self.hp_frac()), 14), border_radius=8)
        screen.blit(font.render("BOSS", True, WHITE), (bar_x, bar_y - 18))

# ================= GAME =================
class Game:
    def __init__(self):
        self.state = "MENU"
        self.high_score = self.load_high_score()
        self.reset(full_reset=True)

    def load_high_score(self):
        try:
            with open("highscore.txt", "r", encoding="utf-8") as f:
                return int(f.read().strip() or "0")
        except Exception:
            return 0

    def save_high_score(self):
        try:
            with open("highscore.txt", "w", encoding="utf-8") as f:
                f.write(str(self.high_score))
        except Exception:
            pass

    def reset(self, full_reset=False):
        self.player = Player()
        self.camera_x = 0

        self.barriers = [
            pygame.Rect(450, 360, 60, 60),
            pygame.Rect(850, 320, 60, 100),
            pygame.Rect(1250, 280, 60, 140),

            pygame.Rect(1700, 360, 60, 60),
            pygame.Rect(2050, 330, 60, 90),
            pygame.Rect(2400, 300, 60, 120),

            pygame.Rect(2900, 360, 60, 60),
            pygame.Rect(3200, 330, 60, 90),
            pygame.Rect(3500, 300, 60, 120),

            pygame.Rect(3950, 360, 60, 60),
            pygame.Rect(4250, 330, 60, 90),
            pygame.Rect(4550, 300, 60, 120),
        ]

        enemy_positions = [
            650, 820, 980, 1150, 1400,
            1750, 1950, 2150, 2350, 2550,
            2900, 3050, 3250, 3450, 3650,
            4000, 4200, 4400, 4600
        ]
        self.enemies = [Enemy(x) for x in enemy_positions]

        self.boss = Boss(4950)
        self.boss_active = False

        self.player_bullets = []
        self.enemy_bullets = []
        self.boss_bullets = []

        self.particles = []

        self.shake_frames = 0
        self.flash_alpha = 0

        self.score = 0 if full_reset else self.score

        self.checkpoints = [1400, 2800, 4100]
        self.last_checkpoint_x = 150

        self.coins = []
        self.pickups = []
        self.spawn_collectibles()

        if self.state == "MENU":
            stop_ambient()
        else:
            start_ambient()

        self.win_played = False

    def spawn_collectibles(self):
        self.coins = []
        rnd = random.Random(7)
        for base in range(350, WORLD_WIDTH - 350, 180):
            if rnd.random() < 0.65:
                y = rnd.choice([300, 330, 360])
                self.coins.append(pygame.Rect(base, y, 16, 16))

        self.pickups = [
            {"type": "HP", "rect": pygame.Rect(900, 280, 18, 18)},
            {"type": "SHIELD", "rect": pygame.Rect(1650, 360, 18, 18)},
            {"type": "SPEED", "rect": pygame.Rect(2400, 270, 18, 18)},
            {"type": "HP", "rect": pygame.Rect(3150, 360, 18, 18)},
            {"type": "SHIELD", "rect": pygame.Rect(4200, 330, 18, 18)},
        ]

    def add_shake_and_flash(self):
        self.shake_frames = SHAKE_FRAMES_ON_HIT
        self.flash_alpha = 170

    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.save_high_score()
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    if e.key == pygame.K_RETURN:
                        self.state = "GAME"
                        start_ambient()
                        self.reset(full_reset=True)

                elif self.state == "GAME":
                    if e.key == pygame.K_w:
                        self.player.jump(self.particles)
                    if e.key == pygame.K_SPACE:
                        now = pygame.time.get_ticks()
                        if self.player.can_shoot(now):
                            self.player_bullets.append(
                                pygame.Rect(self.player.rect.right, self.player.rect.centery - 4, 10, 8)
                            )
                            self.player.mark_shot(now)
                            play(SND_SHOOT)
                            # muzzle particles
                            for _ in range(4):
                                self.particles.append(Particle(self.player.rect.right, self.player.rect.centery,
                                                               random.uniform(1.0, 2.2), random.uniform(-0.6, 0.6),
                                                               life=random.randint(8, 12), size=2, color=(255, 250, 220)))

                elif self.state == "WIN":
                    if e.key == pygame.K_RETURN:
                        self.state = "MENU"
                        stop_ambient()
                        self.reset(full_reset=True)

    def update_camera(self):
        self.camera_x = clamp(self.player.rect.x - WIDTH // 2, 0, WORLD_WIDTH - WIDTH)

    def barrier_blocks_line(self, src_x, src_y, dst_x, dst_y):
        x1, x2 = sorted([src_x, dst_x])
        y = int((src_y + dst_y) / 2)
        for b in self.barriers:
            if x1 < b.centerx < x2 and (b.top <= y <= b.bottom):
                return b
        return None

    def enemy_move_horizontal(self, en: Enemy, target_x, speed):
        if abs(en.rect.x - target_x) < 2:
            return
        dx = speed if en.rect.x < target_x else -speed
        en.rect.x += int(dx)
        for b in self.barriers:
            if en.rect.colliderect(b):
                if dx > 0: en.rect.right = b.left
                else: en.rect.left = b.right
                en.dir *= -1
                break
        en.rect.x = clamp(en.rect.x, 0, WORLD_WIDTH - en.rect.w)

    def enemy_ai_move(self, en: Enemy, now):
        px = self.player.rect.centerx
        ex = en.rect.centerx
        dist = abs(px - ex)
        blocking_bar = self.barrier_blocks_line(ex, en.rect.centery, px, self.player.rect.centery)

        if blocking_bar and dist < ENEMY_AGGRO_RANGE:
            cover_x = (blocking_bar.right + 10) if (px < blocking_bar.centerx) else (blocking_bar.left - en.rect.w - 10)
            en.cover_x = int(clamp(cover_x, 0, WORLD_WIDTH - en.rect.w))
            if now >= en.next_peek:
                en.peek_until = now + ENEMY_PEEK_TIME_MS
                en.next_peek = now + ENEMY_PEEK_INTERVAL_MS + random.randint(-120, 120)
            if now < en.peek_until:
                peek_offset = 28
                target_x = en.cover_x - peek_offset if px < ex else en.cover_x + peek_offset
            else:
                target_x = en.cover_x
            self.enemy_move_horizontal(en, target_x, ENEMY_PATROL_SPEED)
            return

        en.cover_x = None
        if dist < ENEMY_FLEE_RANGE:
            target_x = en.rect.x + (-1 if px > ex else 1) * 140
            self.enemy_move_horizontal(en, target_x, ENEMY_FLEE_SPEED)
        else:
            if en.rect.x >= en.patrol_max: en.dir = -1
            elif en.rect.x <= en.patrol_min: en.dir = 1
            target_x = en.patrol_max if en.dir > 0 else en.patrol_min
            self.enemy_move_horizontal(en, target_x, ENEMY_PATROL_SPEED)

    def enemy_try_shoot(self, en: Enemy, now):
        sx = en.rect.x - self.camera_x
        if not (0 < sx < WIDTH):
            return
        px = self.player.rect.centerx
        ex = en.rect.centerx
        dist = abs(px - ex)
        if dist > ENEMY_SHOOT_RANGE:
            return
        if en.cover_x is not None and now >= en.peek_until:
            return
        if now - en.last_shot < en.delay:
            return

        dx = self.player.rect.centerx - en.rect.centerx
        dy = self.player.rect.centery - en.rect.centery
        distv = max(1.0, math.hypot(dx, dy))
        vx = ENEMY_BULLET_SPEED * dx / distv
        vy = ENEMY_BULLET_SPEED * dy / distv

        r = pygame.Rect(en.rect.left, en.rect.centery - 4, 10, 8)
        self.enemy_bullets.append({"rect": r, "vx": vx, "vy": vy})
        en.last_shot = now
        play(SND_ENEMY_SHOOT)

    def boss_update(self, now):
        if not self.boss_active:
            return

        target_y = clamp(self.player.rect.centery - self.boss.rect.h // 2, 120, 300)
        diff = target_y - self.boss.rect.y
        self.boss.vy = clamp(diff * 0.02, -2.0, 2.0)
        self.boss.rect.y += self.boss.vy

        frac = self.boss.hp_frac()
        if frac > 0.66:
            cooldown, pattern = 720, "single"
        elif frac > 0.33:
            cooldown, pattern = 560, "triple"
        else:
            cooldown, pattern = 460, "burst"

        if not (0 < self.boss.rect.x - self.camera_x < WIDTH):
            return
        if now - self.boss.last_shot < cooldown:
            return

        self.boss.last_shot = now

        def spawn(angle_offset):
            dx = self.player.rect.centerx - self.boss.rect.centerx
            dy = self.player.rect.centery - self.boss.rect.centery
            base = math.atan2(dy, dx)
            ang = base + angle_offset
            vx = BOSS_BULLET_SPEED * math.cos(ang)
            vy = BOSS_BULLET_SPEED * math.sin(ang)
            r = pygame.Rect(self.boss.rect.centerx, self.boss.rect.centery, 14, 10)
            self.boss_bullets.append({"rect": r, "vx": vx, "vy": vy})

        if pattern == "single":
            spawn(0.0)
        elif pattern == "triple":
            for off in (-0.10, 0.0, 0.10): spawn(off)
        else:
            for off in (-0.18, -0.09, 0.0, 0.09, 0.18): spawn(off)

        play(SND_BOSS_SHOOT)

    def update(self):
        self.handle_events()
        dt_ms = clock.get_time()
        if self.state != "GAME":
            return

        now = pygame.time.get_ticks()

        self.player.update(self.barriers, dt_ms, self.particles)
        self.update_camera()

        # checkpoint activation
        for cx in self.checkpoints:
            if self.player.rect.x >= cx:
                self.last_checkpoint_x = cx

        # coins
        for c in self.coins[:]:
            if self.player.rect.colliderect(c):
                self.coins.remove(c)
                self.score += 10
                play(SND_COIN)

        # pickups
        for p in self.pickups[:]:
            if self.player.rect.colliderect(p["rect"]):
                t = p["type"]
                if t == "HP":
                    self.player.hp = min(PLAYER_MAX_HP, self.player.hp + 1)
                elif t == "SHIELD":
                    self.player.shield_ms = 4500
                elif t == "SPEED":
                    self.player.speed_ms = 4500
                self.pickups.remove(p)
                self.score += 25
                play(SND_PICKUP)

        # player bullets
        for b in self.player_bullets[:]:
            b.x += BULLET_SPEED

            if any(b.colliderect(bar) for bar in self.barriers):
                self.player_bullets.remove(b)
                continue

            hit = False
            for en in self.enemies[:]:
                if b.colliderect(en.rect):
                    self.player_bullets.remove(b)
                    en.hp -= 1
                    hit = True
                    # hit sparks
                    for _ in range(12):
                        self.particles.append(Particle(b.x, b.y,
                                                       random.uniform(-2.5, 2.5),
                                                       random.uniform(-2.0, 2.0),
                                                       life=random.randint(10, 16),
                                                       size=random.randint(2, 3),
                                                       color=(255, 240, 200),
                                                       gravity=0.05))
                    if en.hp <= 0:
                        self.enemies.remove(en)
                        self.score += 50
                    break
            if hit:
                continue

            if self.boss_active and b.colliderect(self.boss.rect):
                self.player_bullets.remove(b)
                self.boss.hp -= 1
                self.score += 5
                for _ in range(16):
                    self.particles.append(Particle(b.x, b.y,
                                                   random.uniform(-3, 3),
                                                   random.uniform(-3, 3),
                                                   life=random.randint(12, 18),
                                                   size=random.randint(2, 4),
                                                   color=(255, 220, 240),
                                                   gravity=0.05))
                if self.boss.hp <= 0:
                    self.state = "WIN"
                    stop_ambient()
                    if not self.win_played:
                        play(SND_WIN)
                        self.win_played = True
                continue

            if b.x < -200 or b.x > WORLD_WIDTH + 200:
                self.player_bullets.remove(b)

        # enemy ai + shoot
        for en in self.enemies:
            self.enemy_ai_move(en, now)
            self.enemy_try_shoot(en, now)

        for eb in self.enemy_bullets[:]:
            eb["rect"].x += eb["vx"]
            eb["rect"].y += eb["vy"]

            if any(eb["rect"].colliderect(bar) for bar in self.barriers):
                self.enemy_bullets.remove(eb)
                continue

            if eb["rect"].colliderect(self.player.rect):
                self.enemy_bullets.remove(eb)
                took = self.player.damage()
                if took:
                    play(SND_HIT)
                    self.add_shake_and_flash()
                    for _ in range(18):
                        self.particles.append(Particle(self.player.rect.centerx, self.player.rect.centery,
                                                       random.uniform(-2.2, 2.2),
                                                       random.uniform(-2.2, 2.2),
                                                       life=random.randint(10, 18),
                                                       size=random.randint(2, 4),
                                                       color=(255, 240, 240),
                                                       gravity=0.06))

            r = eb["rect"]
            if r.x < -200 or r.x > WORLD_WIDTH + 200 or r.y < -200 or r.y > HEIGHT + 200:
                if eb in self.enemy_bullets:
                    self.enemy_bullets.remove(eb)

        if not self.enemies:
            self.boss_active = True
        self.boss_update(now)

        for bb in self.boss_bullets[:]:
            bb["rect"].x += bb["vx"]
            bb["rect"].y += bb["vy"]

            if any(bb["rect"].colliderect(bar) for bar in self.barriers):
                self.boss_bullets.remove(bb)
                continue

            if bb["rect"].colliderect(self.player.rect):
                self.boss_bullets.remove(bb)
                took = self.player.damage()
                if took:
                    play(SND_HIT)
                    self.add_shake_and_flash()
                    for _ in range(22):
                        self.particles.append(Particle(self.player.rect.centerx, self.player.rect.centery,
                                                       random.uniform(-2.5, 2.5),
                                                       random.uniform(-2.5, 2.5),
                                                       life=random.randint(12, 20),
                                                       size=random.randint(2, 4),
                                                       color=(255, 240, 240),
                                                       gravity=0.06))

            r = bb["rect"]
            if r.x < -200 or r.x > WORLD_WIDTH + 200 or r.y < -200 or r.y > HEIGHT + 200:
                if bb in self.boss_bullets:
                    self.boss_bullets.remove(bb)

        # particles
        for p in self.particles[:]:
            p.update()
            if p.life <= 0:
                self.particles.remove(p)

        # death -> respawn
        if self.player.hp <= 0:
            self.player.hp = PLAYER_MAX_HP
            self.player.invuln = 60
            self.player.vel_y = 0
            self.player.jumps = 2
            self.player.rect.x = self.last_checkpoint_x
            self.player.rect.y = GROUND_Y - self.player.rect.h
            self.player_bullets.clear()
            self.enemy_bullets.clear()
            self.boss_bullets.clear()
            self.add_shake_and_flash()

        if self.score > self.high_score:
            self.high_score = self.score

    def add_shake_and_flash(self):
        self.shake_frames = SHAKE_FRAMES_ON_HIT
        self.flash_alpha = 170

    def draw_ui_panel(self, x, y, w, h, alpha=160):
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(s, (0, 0, 0, alpha), (0, 0, w, h), border_radius=14)
        pygame.draw.rect(s, (255, 255, 255, 40), (0, 0, w, h), 2, border_radius=14)
        screen.blit(s, (x, y))

    def draw_hp(self):
        self.draw_ui_panel(14, 12, 190, 74, 150)

        pygame.draw.rect(screen, GRAY, (28, 30, 150, 14), border_radius=8)
        pygame.draw.rect(screen, RED, (28, 30, int(150 * self.player.hp / PLAYER_MAX_HP), 14), border_radius=8)
        screen.blit(font.render("HP", True, WHITE), (28, 12))

        y = 52
        if self.player.shield_ms > 0:
            screen.blit(font.render(f"SHIELD {self.player.shield_ms//1000+1}s", True, PICKUP_SHIELD_C), (28, y))
            y += 18
        if self.player.speed_ms > 0:
            screen.blit(font.render(f"SPEED  {self.player.speed_ms//1000+1}s", True, PICKUP_SPEED_C), (28, y))

    def draw_score(self):
        self.draw_ui_panel(WIDTH - 220, HEIGHT - 88, 206, 76, 150)
        s = font.render(f"SCORE: {self.score}", True, WHITE)
        hs = font.render(f"HIGH : {self.high_score}", True, WHITE)
        screen.blit(s, (WIDTH - 208, HEIGHT - 78))
        screen.blit(hs, (WIDTH - 208, HEIGHT - 52))

    def draw(self):
        shake_x = 0
        if getattr(self, "shake_frames", 0) > 0:
            self.shake_frames -= 1
            shake_x = random.randint(-SHAKE_INTENSITY, SHAKE_INTENSITY)

        draw_sky()
        draw_mountains(self.camera_x, shake_x)
        draw_clouds(self.camera_x, shake_x)

        # Fog layer
        screen.blit(_fog, (0, 0))

        draw_ground(shake_x, self.camera_x)

        if self.state == "MENU":
            title = font_big.render("RUNNER", True, WHITE)
            tip1 = font_mid.render("ENTER: Start", True, WHITE)
            tip2 = font.render("A/D: Move   W: Double Jump   SPACE: Shoot", True, WHITE)
            tip3 = font.render("Now with shadows, fog, particles, vignette, and UI panels.", True, WHITE)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 150))
            screen.blit(tip1, (WIDTH//2 - tip1.get_width()//2, 220))
            screen.blit(tip2, (WIDTH//2 - tip2.get_width()//2, 265))
            screen.blit(tip3, (WIDTH//2 - tip3.get_width()//2, 295))
            return

        # Barriers
        for b in self.barriers:
            pygame.draw.rect(screen, BARRIER_C,
                             (world_to_screen_x(b.x, self.camera_x, shake_x), b.y, b.w, b.h),
                             border_radius=8)

        # Coins (glow)
        for c in self.coins:
            cx = world_to_screen_x(c.centerx, self.camera_x, shake_x)
            cy = c.centery
            glow = pygame.Surface((28, 28), pygame.SRCALPHA)
            pygame.draw.circle(glow, (255, 240, 180, 80), (14, 14), 12)
            screen.blit(glow, (cx - 14, cy - 14))
            pygame.draw.circle(screen, COIN_C, (cx, cy), 8)

        # Pickups (glow)
        for p in self.pickups:
            r = p["rect"]
            color = PICKUP_HP_C if p["type"] == "HP" else PICKUP_SHIELD_C if p["type"] == "SHIELD" else PICKUP_SPEED_C
            rx = world_to_screen_x(r.x, self.camera_x, shake_x)
            glow = pygame.Surface((32, 32), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*color, 65), (16, 16), 13)
            screen.blit(glow, (rx - 7, r.y - 7))
            pygame.draw.rect(screen, color, (rx, r.y, r.w, r.h), border_radius=6)

        # Checkpoints (flag)
        for cx in [1400, 2800, 4100]:
            sx = world_to_screen_x(cx, self.camera_x, shake_x)
            pygame.draw.line(screen, WHITE, (sx, GROUND_Y), (sx, GROUND_Y - 55), 3)
            pygame.draw.polygon(screen, WHITE, [(sx, GROUND_Y - 55), (sx + 24, GROUND_Y - 45), (sx, GROUND_Y - 35)])

        # Bullets (with small glow)
        for pb in self.player_bullets:
            bx = world_to_screen_x(pb.x, self.camera_x, shake_x)
            glow = pygame.Surface((22, 16), pygame.SRCALPHA)
            pygame.draw.ellipse(glow, (255, 245, 200, 70), (0, 0, 22, 16))
            screen.blit(glow, (bx - 6, pb.y - 4))
            pygame.draw.rect(screen, BULLET_C, (bx, pb.y, pb.w, pb.h), border_radius=4)

        for eb in self.enemy_bullets:
            r = eb["rect"]
            bx = world_to_screen_x(r.x, self.camera_x, shake_x)
            pygame.draw.rect(screen, ENEMY_BULLET_C, (bx, r.y, r.w, r.h), border_radius=4)

        for bb in self.boss_bullets:
            r = bb["rect"]
            bx = world_to_screen_x(r.x, self.camera_x, shake_x)
            pygame.draw.rect(screen, BOSS_BULLET_C, (bx, r.y, r.w, r.h), border_radius=4)

        # Enemies + Boss + Player
        for en in self.enemies:
            en.draw(self.camera_x, shake_x)

        if self.boss_active:
            self.boss.draw(self.camera_x, shake_x)

        self.player.draw(self.camera_x, shake_x)

        # Particles
        for p in self.particles:
            p.draw(self.camera_x, shake_x)

        # Hit flash overlay
        if getattr(self, "flash_alpha", 0) > 0:
            self.flash_alpha = max(0, self.flash_alpha - FLASH_DECAY)
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((255, 255, 255, self.flash_alpha))
            screen.blit(overlay, (0, 0))

        # Vignette at the end
        screen.blit(_vignette, (0, 0))

        # UI
        self.draw_hp()
        self.draw_score()

        if self.state == "WIN":
            w = font_big.render("YOU WIN!", True, WHITE)
            p = font.render("Press ENTER to return to MENU", True, WHITE)
            screen.blit(w, (WIDTH//2 - w.get_width()//2, 180))
            screen.blit(p, (WIDTH//2 - p.get_width()//2, 240))

# ================= RUN =================
game = Game()
while True:
    clock.tick(FPS)
    game.update()
    game.draw()
    pygame.display.update()
