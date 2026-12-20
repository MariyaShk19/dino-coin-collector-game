import pygame

import random

import math

# ============================================================

# INITIALIZATION

# ============================================================

pygame.init()

WIDTH = 1000

HEIGHT = 500

GROUND_Y = 390

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Dino Adventure")

clock = pygame.time.Clock()

FPS = 60

# ============================================================

# COLORS

# ============================================================

WHITE = (255, 255, 255)

BLACK = (25, 25, 30)

SKY_TOP = (105, 190, 245)

SKY_BOTTOM = (220, 245, 255)

SUN = (255, 220, 90)

SUN_GLOW = (255, 235, 150)

MOUNTAIN_BACK = (155, 190, 205)

MOUNTAIN_FRONT = (110, 155, 175)

GROUND = (205, 235, 180)

GROUND_DARK = (150, 195, 120)

GRASS = (75, 150, 70)

DINO_DARK = (35, 65, 45)

DINO_GREEN = (50, 130, 70)

DINO_LIGHT = (85, 165, 90)

CACTUS = (45, 145, 75)

CACTUS_DARK = (30, 105, 55)

CACTUS_LIGHT = (90, 175, 95)

CLOUD = (255, 255, 255)

CLOUD_SHADOW = (225, 240, 248)

# ============================================================

# COIN COLORS

# ============================================================

COIN_GOLD = (255, 190, 30)

COIN_LIGHT = (255, 225, 80)

COIN_DARK = (210, 135, 10)

# ============================================================

# FONTS

# ============================================================

font = pygame.font.SysFont("arial", 28, bold=True)

small_font = pygame.font.SysFont("arial", 20)

big_font = pygame.font.SysFont("arial", 70, bold=True)

title_font = pygame.font.SysFont("arial", 82, bold=True)

# ============================================================

# BACKGROUND

# ============================================================


def draw_gradient_background():

    for y in range(HEIGHT):

        ratio = y / HEIGHT

        r = int(SKY_TOP[0] * (1 - ratio) + SKY_BOTTOM[0] * ratio)

        g = int(SKY_TOP[1] * (1 - ratio) + SKY_BOTTOM[1] * ratio)

        b = int(SKY_TOP[2] * (1 - ratio) + SKY_BOTTOM[2] * ratio)

        pygame.draw.line(

            screen,

            (r, g, b),

            (0, y),

            (WIDTH, y)

        )


def draw_sun():

    for radius in range(75, 35, -5):

        alpha_surface = pygame.Surface(

            (radius * 2, radius * 2),

            pygame.SRCALPHA

        )

        alpha = int(5 + (75 - radius) * 1.2)

        pygame.draw.circle(

            alpha_surface,

            (*SUN_GLOW, alpha),

            (radius, radius),

            radius

        )

        screen.blit(

            alpha_surface,

            (WIDTH - 180 - radius, 75 - radius)

        )

    pygame.draw.circle(

        screen,

        SUN,

        (WIDTH - 180, 75),

        35

    )


def draw_mountains():

    points = [

        (0, GROUND_Y),

        (0, 280),

        (100, 210),

        (190, 290),

        (300, 190),

        (420, 285),

        (530, 215),

        (650, 290),

        (770, 185),

        (900, 280),

        (1000, 220),

        (1000, GROUND_Y)

    ]

    pygame.draw.polygon(

        screen,

        MOUNTAIN_BACK,

        points

    )

    # Snow caps

    pygame.draw.polygon(

        screen,

        (225, 240, 245),

        [

            (100, 210),

            (75, 235),

            (100, 225),

            (120, 235)

        ]

    )

    pygame.draw.polygon(

        screen,

        (225, 240, 245),

        [

            (300, 190),

            (270, 225),

            (300, 210),

            (325, 225)

        ]

    )

    pygame.draw.polygon(

        screen,

        (225, 240, 245),

        [

            (770, 185),

            (740, 220),

            (770, 205),

            (800, 220)

        ]

    )

    front_points = [

        (0, GROUND_Y),

        (0, 325),

        (140, 255),

        (260, 330),

        (390, 250),

        (510, 325),

        (650, 260),

        (790, 330),

        (900, 250),

        (1000, 315),

        (1000, GROUND_Y)

    ]

    pygame.draw.polygon(

        screen,

        MOUNTAIN_FRONT,

        front_points

    )


# ============================================================

# CLOUD

# ============================================================

class Cloud:

    def __init__(self, x=None):

        self.x = x if x is not None else random.randint(0, WIDTH)

        self.y = random.randint(60, 180)

        self.speed = random.uniform(15, 35)

        self.scale = random.uniform(0.7, 1.4)

    def update(self, dt):

        self.x -= self.speed * dt

        if self.x < -180:

            self.x = WIDTH + random.randint(50, 200)

            self.y = random.randint(60, 180)

            self.scale = random.uniform(0.7, 1.4)

    def draw(self, surface):

        s = self.scale

        x = int(self.x)

        y = int(self.y)

        pygame.draw.ellipse(

            surface,

            CLOUD_SHADOW,

            (

                x,

                y + int(12 * s),

                int(110 * s),

                int(35 * s)

            )

        )

        pygame.draw.circle(

            surface,

            CLOUD,

            (x + int(25 * s), y),

            int(25 * s)

        )

        pygame.draw.circle(

            surface,

            CLOUD,

            (x + int(55 * s), y - int(15 * s)),

            int(32 * s)

        )

        pygame.draw.circle(

            surface,

            CLOUD,

            (x + int(90 * s), y),

            int(27 * s)

        )

        pygame.draw.ellipse(

            surface,

            CLOUD,

            (

                x,

                y,

                int(115 * s),

                int(35 * s)

            )

        )


# ============================================================

# DINO

# ============================================================

class Dino:

    def __init__(self):

        self.x = 100

        self.width = 65

        self.height = 75

        self.y = GROUND_Y - self.height

        self.vel_y = 0

        self.gravity = 1900

        self.jump_power = -720

        self.on_ground = True

        self.animation_timer = 0

        self.leg_state = False

        self.jump_squash = 0

    def jump(self):

        if self.on_ground:

            self.vel_y = self.jump_power

            self.on_ground = False

            self.jump_squash = 0.15

            create_dust(

                self.x + 20,

                GROUND_Y

            )

    def update(self, dt):

        self.vel_y += self.gravity * dt

        self.y += self.vel_y * dt

        ground = GROUND_Y - self.height

        if self.y >= ground:

            if not self.on_ground:

                create_dust(

                    self.x + 20,

                    GROUND_Y

                )

            self.y = ground

            self.vel_y = 0

            self.on_ground = True

        self.animation_timer += dt

        if self.animation_timer >= 0.12:

            self.leg_state = not self.leg_state

            self.animation_timer = 0

        self.jump_squash = max(

            0,

            self.jump_squash - dt

        )

    def draw(self, surface):

        x = int(self.x)

        y = int(self.y)

        # Tail

        pygame.draw.polygon(

            surface,

            DINO_DARK,

            [

                (x + 8, y + 45),

                (x - 28, y + 58),

                (x - 5, y + 32)

            ]

        )

        pygame.draw.line(

            surface,

            DINO_LIGHT,

            (x - 4, y + 43),

            (x - 20, y + 52),

            3

        )

        # Body

        body = pygame.Rect(

            x + 10,

            y + 25,

            45,

            42

        )

        pygame.draw.ellipse(

            surface,

            DINO_GREEN,

            body

        )

        # Belly

        pygame.draw.ellipse(

            surface,

            DINO_LIGHT,

            (

                x + 30,

                y + 35,

                23,

                27

            )

        )

        # Neck

        pygame.draw.rect(

            surface,

            DINO_GREEN,

            (

                x + 38,

                y + 10,

                22,

                35

            ),

            border_radius=7

        )

        # Head

        pygame.draw.ellipse(

            surface,

            DINO_GREEN,

            (

                x + 35,

                y,

                48,

                38

            )

        )

        # Snout

        pygame.draw.rect(

            surface,

            DINO_GREEN,

            (

                x + 67,

                y + 16,

                25,

                17

            ),

            border_radius=5

        )

        # Nose

        pygame.draw.circle(

            surface,

            DINO_DARK,

            (x + 88, y + 20),

            3

        )

        # Eye

        pygame.draw.circle(

            surface,

            WHITE,

            (x + 66, y + 12),

            6

        )

        pygame.draw.circle(

            surface,

            BLACK,

            (x + 68, y + 12),

            3

        )

        # Mouth

        pygame.draw.line(

            surface,

            DINO_DARK,

            (x + 70, y + 30),

            (x + 88, y + 29),

            2

        )

        # Arm

        pygame.draw.line(

            surface,

            DINO_DARK,

            (x + 52, y + 40),

            (x + 65, y + 51),

            5

        )

        pygame.draw.line(

            surface,

            DINO_DARK,

            (x + 65, y + 51),

            (x + 71, y + 48),

            3

        )

        # Legs

        if self.on_ground:

            if self.leg_state:

                leg1 = [

                    (x + 22, y + 62),

                    (x + 17, y + 78),

                    (x + 9, y + 78)

                ]

                leg2 = [

                    (x + 43, y + 62),

                    (x + 48, y + 78),

                    (x + 57, y + 78)

                ]

            else:

                leg1 = [

                    (x + 22, y + 62),

                    (x + 27, y + 78),

                    (x + 34, y + 78)

                ]

                leg2 = [

                    (x + 43, y + 62),

                    (x + 38, y + 78),

                    (x + 31, y + 78)

                ]

        else:

            leg1 = [

                (x + 22, y + 62),

                (x + 16, y + 70),

                (x + 10, y + 68)

            ]

            leg2 = [

                (x + 43, y + 62),

                (x + 49, y + 70),

                (x + 56, y + 68)

            ]

        pygame.draw.lines(

            surface,

            DINO_DARK,

            False,

            leg1,

            6

        )

        pygame.draw.lines(

            surface,

            DINO_DARK,

            False,

            leg2,

            6

        )

    def rect(self):

        return pygame.Rect(

            self.x + 15,

            self.y + 15,

            55,

            55

        )


# ============================================================

# COIN

# ============================================================

class Coin:

    def __init__(self, x, y):

        self.x = float(x)

        self.y = float(y)

        self.radius = 13

        # Animation

        self.timer = random.uniform(0, math.pi * 2)

        # Width changes to simulate spinning

        self.spin = random.uniform(5, 8)

        # Collection animation

        self.collected = False

        self.collect_timer = 0

    def update(self, speed, dt):

        # Move with the world

        self.x -= speed * dt

        # Rotation animation

        self.timer += self.spin * dt

        # Collection animation

        if self.collected:

            self.collect_timer += dt

            self.y -= 100 * dt

    def draw(self, surface):

        if self.collected:

            # Small sparkle when collected

            alpha = max(

                0,

                int(255 * (1 - self.collect_timer / 0.25))

            )

            sparkle = pygame.Surface(

                (50, 50),

                pygame.SRCALPHA

            )

            cx = 25

            cy = 25

            pygame.draw.line(

                sparkle,

                (255, 230, 80, alpha),

                (cx - 12, cy),

                (cx + 12, cy),

                3

            )

            pygame.draw.line(

                sparkle,

                (255, 230, 80, alpha),

                (cx, cy - 12),

                (cx, cy + 12),

                3

            )

            surface.blit(

                sparkle,

                (

                    int(self.x - 25),

                    int(self.y - 25)

                )

            )

            return

        # Simulate coin spinning

        width_scale = abs(math.cos(self.timer))

        coin_width = max(

            3,

            int(self.radius * 2 * width_scale)

        )

        center_x = int(self.x)

        center_y = int(self.y)

        # Outer coin

        pygame.draw.ellipse(

            surface,

            COIN_DARK,

            (

                center_x - coin_width // 2 - 2,

                center_y - self.radius - 2,

                coin_width + 4,

                self.radius * 2 + 4

            )

        )

        # Gold center

        pygame.draw.ellipse(

            surface,

            COIN_GOLD,

            (

                center_x - coin_width // 2,

                center_y - self.radius,

                coin_width,

                self.radius * 2

            )

        )

        # Shine

        if coin_width > 7:

            pygame.draw.circle(

                surface,

                COIN_LIGHT,

                (

                    center_x - max(2, coin_width // 5),

                    center_y - 5

                ),

                3

            )

        # "$" / coin symbol

        if coin_width > 12:

            pygame.draw.line(

                surface,

                COIN_DARK,

                (

                    center_x,

                    center_y - 6

                ),

                (

                    center_x,

                    center_y + 6

                ),

                2

            )

    def rect(self):
        # Slightly generous hitbox for smooth coin collection.
        return pygame.Rect(
            int(self.x - self.radius - 4),
            int(self.y - self.radius - 4),
            self.radius * 2 + 8,
            self.radius * 2 + 8
        )

        return pygame.Rect(

            int(self.x - self.radius),

            int(self.y - self.radius),

            self.radius * 2,

            self.radius * 2

        )


# ============================================================

# CACTUS

# ============================================================

class Obstacle:

    def __init__(self):

        self.width = random.randint(30, 45)

        self.height = random.randint(50, 90)

        self.x = WIDTH + 20

        self.y = GROUND_Y - self.height

        self.variant = random.randint(0, 2)

    def update(self, speed, dt):

        self.x -= speed * dt

    def draw(self, surface):

        x = int(self.x)

        y = int(self.y)

        pygame.draw.rect(

            surface,

            CACTUS,

            (

                x,

                y,

                self.width,

                self.height

            ),

            border_radius=8

        )

        pygame.draw.rect(

            surface,

            CACTUS_DARK,

            (

                x,

                y,

                7,

                self.height

            ),

            border_radius=5

        )

        pygame.draw.line(

            surface,

            CACTUS_LIGHT,

            (x + 12, y + 8),

            (x + 12, y + self.height - 8),

            3

        )

        # Left arm

        if self.variant != 2:

            arm_y = y + 25

            pygame.draw.rect(

                surface,

                CACTUS,

                (

                    x - 15,

                    arm_y,

                    15,

                    9

                ),

                border_radius=4

            )

            pygame.draw.rect(

                surface,

                CACTUS,

                (

                    x - 15,

                    arm_y - 12,

                    9,

                    20

                ),

                border_radius=4

            )

        # Right arm

        if self.variant != 1:

            arm_y = y + 45

            pygame.draw.rect(

                surface,

                CACTUS,

                (

                    x + self.width,

                    arm_y,

                    15,

                    9

                ),

                border_radius=4

            )

            pygame.draw.rect(

                surface,

                CACTUS,

                (

                    x + self.width + 6,

                    arm_y - 10,

                    9,

                    20

                ),

                border_radius=4

            )

    def rect(self):

        return pygame.Rect(

            self.x + 4,

            self.y + 5,

            self.width - 8,

            self.height - 5

        )


# ============================================================

# DUST PARTICLES

# ============================================================

particles = []


class Dust:

    def __init__(self, x, y):

        self.x = x

        self.y = y

        self.vel_x = random.uniform(-80, 20)

        self.vel_y = random.uniform(-80, -20)

        self.life = random.uniform(0.25, 0.5)

        self.max_life = self.life

        self.size = random.randint(2, 5)

    def update(self, dt):

        self.x += self.vel_x * dt

        self.y += self.vel_y * dt

        self.vel_y += 150 * dt

        self.life -= dt

    def draw(self, surface):

        if self.life <= 0:

            return

        alpha = int(

            255 * self.life / self.max_life

        )

        particle_surface = pygame.Surface(

            (self.size * 2, self.size * 2),

            pygame.SRCALPHA

        )

        pygame.draw.circle(

            particle_surface,

            (150, 140, 110, alpha),

            (self.size, self.size),

            self.size

        )

        surface.blit(

            particle_surface,

            (int(self.x), int(self.y))

        )


def create_dust(x, y):

    for _ in range(5):

        particles.append(

            Dust(x, y)

        )


# ============================================================

# GROUND

# ============================================================

ground_offset = 0


def draw_ground(offset):

    pygame.draw.rect(

        screen,

        GROUND,

        (

            0,

            GROUND_Y,

            WIDTH,

            HEIGHT - GROUND_Y

        )

    )

    pygame.draw.line(

        screen,

        GRASS,

        (0, GROUND_Y),

        (WIDTH, GROUND_Y),

        5

    )

    for x in range(-50, WIDTH + 50, 50):

        xpos = x - int(offset % 50)

        pygame.draw.line(

            screen,

            GROUND_DARK,

            (xpos, GROUND_Y + 18),

            (xpos + 12, GROUND_Y + 18),

            3

        )

    for x in range(-20, WIDTH + 20, 90):

        xpos = x - int(offset % 90)

        pygame.draw.line(

            screen,

            GRASS,

            (xpos, GROUND_Y + 5),

            (xpos - 4, GROUND_Y - 3),

            2

        )

        pygame.draw.line(

            screen,

            GRASS,

            (xpos, GROUND_Y + 5),

            (xpos + 5, GROUND_Y - 2),

            2

        )


# ============================================================

# CREATE COINS

# ============================================================

def create_coin_line(x, y, amount=5, spacing=42):

    new_coins = []

    for i in range(amount):

        # Slight wave pattern

        wave_y = y + math.sin(i * 0.8) * 12

        new_coins.append(

            Coin(

                x + i * spacing,

                wave_y

            )

        )

    return new_coins


# ============================================================

# GAME RESET

# ============================================================

def reset_game():

    return {

        "dino": Dino(),

        "obstacles": [],

        "coins": [],

        "clouds": [

            Cloud(100),

            Cloud(350),

            Cloud(650),

            Cloud(900)

        ],

        "score": 0,

        "coins_collected": 0,

        "speed": 300,

        "spawn_timer": 0,

        "next_spawn": random.uniform(1.2, 1.8),

        "coin_timer": 0,

        "next_coin_spawn": random.uniform(1.0, 2.0),

        "game_over": False,

        "started": False,

        "ground_offset": 0

    }


game = reset_game()

high_score = 0

# ============================================================

# MAIN LOOP

# ============================================================

running = True

while running:

    dt = clock.tick(FPS) / 1000.0

    dt = min(dt, 0.033)

    # ========================================================

    # EVENTS

    # ========================================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            # Start / jump

            if event.key in (

                pygame.K_SPACE,

                pygame.K_UP

            ):

                if not game["game_over"]:

                    game["started"] = True

                    game["dino"].jump()

            # Restart

            if event.key == pygame.K_r:

                if game["game_over"]:

                    old_high_score = high_score

                    game = reset_game()

                    high_score = old_high_score

            # Quit

            if event.key == pygame.K_ESCAPE:

                running = False

    # ========================================================

    # UPDATE GAME

    # ========================================================

    if game["started"] and not game["game_over"]:

        # ----------------------------------------------------

        # SCORE

        # ----------------------------------------------------

        game["score"] += 60 * dt

        # ----------------------------------------------------

        # SPEED

        # ----------------------------------------------------

        game["speed"] += 7 * dt

        game["speed"] = min(

            game["speed"],

            650

        )

        # ----------------------------------------------------

        # DINO

        # ----------------------------------------------------

        game["dino"].update(dt)

        # ----------------------------------------------------

        # CLOUDS

        # ----------------------------------------------------

        for cloud in game["clouds"]:

            cloud.update(dt)

        # ----------------------------------------------------

        # OBSTACLES

        # ----------------------------------------------------

        game["spawn_timer"] += dt

        if game["spawn_timer"] >= game["next_spawn"]:

            game["obstacles"].append(

                Obstacle()

            )

            game["spawn_timer"] = 0

            minimum = max(

                0.75,

                1.4 - game["speed"] / 1000

            )

            maximum = max(

                1.1,

                1.9 - game["speed"] / 1000

            )

            game["next_spawn"] = random.uniform(

                minimum,

                maximum

            )

        for obstacle in game["obstacles"]:

            obstacle.update(

                game["speed"],

                dt

            )

        game["obstacles"] = [

            obstacle

            for obstacle in game["obstacles"]

            if obstacle.x > -150

        ]

        # ----------------------------------------------------

        # COIN SPAWNING
        # ----------------------------------------------------
        # Coins now form a clear trail over the next cactus.
        # This makes the game feel more like a runner such as
        # Subway Surfers: jump, follow the coin trail, collect!
        game["coin_timer"] += dt

        if game["coin_timer"] >= game["next_coin_spawn"]:

            upcoming_obstacle = None

            # Find the next cactus that is approaching.
            for obstacle in game["obstacles"]:
                if obstacle.x > WIDTH - 160:
                    if (
                        upcoming_obstacle is None
                        or obstacle.x < upcoming_obstacle.x
                    ):
                        upcoming_obstacle = obstacle

            if upcoming_obstacle is not None:
                # Create a smooth arc of coins over the cactus.
                coin_count = 7
                spacing = 42
                start_x = upcoming_obstacle.x - 120

                for i in range(coin_count):
                    progress = i / (coin_count - 1)

                    # Arc shape: low -> high -> low.
                    arc_height = math.sin(progress * math.pi) * 120

                    coin_x = start_x + i * spacing
                    coin_y = GROUND_Y - 45 - arc_height

                    # Always keep the coins safely above the cactus.
                    coin_y = min(
                        coin_y,
                        upcoming_obstacle.y - 35
                    )

                    game["coins"].append(
                        Coin(coin_x, coin_y)
                    )

            else:
                # No cactus nearby: place a simple low trail.
                new_coins = create_coin_line(
                    WIDTH + 50,
                    GROUND_Y - 55,
                    amount=5,
                    spacing=45
                )

                game["coins"].extend(new_coins)

            game["coin_timer"] = 0

            # Leave enough space between coin trails.
            game["next_coin_spawn"] = random.uniform(1.4, 2.0)

        # ----------------------------------------------------
        # MOVE COINS

        # ----------------------------------------------------

        for coin in game["coins"]:

            coin.update(

                game["speed"],

                dt

            )

        # ----------------------------------------------------

        # COIN COLLECTION

        # ----------------------------------------------------

        dino_rect = game["dino"].rect()

        for coin in game["coins"]:

            if not coin.collected:

                if dino_rect.colliderect(

                    coin.rect()

                ):

                    coin.collected = True

                    game["coins_collected"] += 1

                    # Bonus score for collecting coin

                    game["score"] += 25

                    # Coin collection particles

                    create_dust(

                        coin.x,

                        coin.y

                    )

        # Remove old coins

        game["coins"] = [

            coin

            for coin in game["coins"]

            if coin.x > -50

            and (

                not coin.collected

                or coin.collect_timer < 0.25

            )

        ]

        # ----------------------------------------------------

        # COLLISION

        # ----------------------------------------------------

        for obstacle in game["obstacles"]:

            if dino_rect.colliderect(

                obstacle.rect()

            ):

                game["game_over"] = True

                high_score = max(

                    high_score,

                    int(game["score"])

                )

                break

        # ----------------------------------------------------

        # GROUND

        # ----------------------------------------------------

        game["ground_offset"] += (

            game["speed"] * dt

        )

        # ----------------------------------------------------

        # RUNNING DUST

        # ----------------------------------------------------

        if game["dino"].on_ground:

            if random.random() < 0.08:

                particles.append(

                    Dust(

                        game["dino"].x +

                        random.randint(0, 30),

                        GROUND_Y + 3

                    )

                )

    # ========================================================

    # PARTICLES

    # ========================================================

    for particle in particles:

        particle.update(dt)

    particles[:] = [

        particle

        for particle in particles

        if particle.life > 0

    ]

    # ========================================================

    # DRAW

    # ========================================================

    draw_gradient_background()

    draw_sun()

    draw_mountains()

    # Clouds

    for cloud in game["clouds"]:

        cloud.draw(screen)

    # Ground

    draw_ground(

        game["ground_offset"]

    )

    # Particles

    for particle in particles:

        particle.draw(screen)

    # Coins

    for coin in game["coins"]:

        coin.draw(screen)

    # Obstacles

    for obstacle in game["obstacles"]:

        obstacle.draw(screen)

    # Dino

    game["dino"].draw(screen)

    # ========================================================

    # SCORE

    # ========================================================

    score_text = font.render(

        f"SCORE  {int(game['score']):05d}",

        True,

        BLACK

    )

    screen.blit(

        score_text,

        (25, 20)

    )

    # ========================================================

    # COIN UI

    # ========================================================

    # Draw a coin next to the counter

    pygame.draw.circle(

        screen,

        COIN_DARK,

        (WIDTH - 145, 35),

        14

    )

    pygame.draw.circle(

        screen,

        COIN_GOLD,

        (WIDTH - 145, 35),

        11

    )

    pygame.draw.circle(

        screen,

        COIN_LIGHT,

        (WIDTH - 149, 31),

        3

    )

    coin_text = font.render(

        f"{game['coins_collected']:03d}",

        True,

        BLACK

    )

    screen.blit(

        coin_text,

        (

            WIDTH - 120,

            19

        )

    )

    # ========================================================

    # HIGH SCORE

    # ========================================================

    high_text = small_font.render(

        f"BEST  {high_score:05d}",

        True,

        BLACK

    )

    screen.blit(

        high_text,

        (25, 55)

    )

    # ========================================================

    # START SCREEN

    # ========================================================

    if not game["started"]:

        overlay = pygame.Surface(

            (WIDTH, HEIGHT),

            pygame.SRCALPHA

        )

        overlay.fill(

            (20, 40, 50, 70)

        )

        screen.blit(

            overlay,

            (0, 0)

        )

        title = title_font.render(

            "DINO RUNNER",

            True,

            WHITE

        )

        screen.blit(

            title,

            (

                WIDTH // 2 -

                title.get_width() // 2,

                120

            )

        )

        instruction = font.render(

            "PRESS SPACE TO START",

            True,

            WHITE

        )

        screen.blit(

            instruction,

            (

                WIDTH // 2 -

                instruction.get_width() // 2,

                230

            )

        )

        controls = small_font.render(

            "SPACE / ↑  Jump     ESC  Quit",

            True,

            WHITE

        )

        screen.blit(

            controls,

            (

                WIDTH // 2 -

                controls.get_width() // 2,

                275

            )

        )

    # ========================================================

    # GAME OVER

    # ========================================================

    if game["game_over"]:

        overlay = pygame.Surface(

            (WIDTH, HEIGHT),

            pygame.SRCALPHA

        )

        overlay.fill(

            (10, 20, 25, 130)

        )

        screen.blit(

            overlay,

            (0, 0)

        )

        game_over_text = big_font.render(

            "GAME OVER",

            True,

            WHITE

        )

        screen.blit(

            game_over_text,

            (

                WIDTH // 2 -

                game_over_text.get_width() // 2,

                110

            )

        )

        score_message = font.render(

            f"Score: {int(game['score'])}   Best: {high_score}",

            True,

            WHITE

        )

        screen.blit(

            score_message,

            (

                WIDTH // 2 -

                score_message.get_width() // 2,

                195

            )

        )

        # Coin result

        coin_message = font.render(

            f"Coins Collected: {game['coins_collected']}",

            True,

            COIN_LIGHT

        )

        screen.blit(

            coin_message,

            (

                WIDTH // 2 -

                coin_message.get_width() // 2,

                235

            )

        )

        restart = font.render(

            "PRESS R TO RESTART",

            True,

            SUN

        )

        screen.blit(

            restart,

            (

                WIDTH // 2 -

                restart.get_width() // 2,

                290

            )

        )

    # ========================================================

    # DISPLAY

    # ========================================================

    pygame.display.flip()


pygame.quit()