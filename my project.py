import pygame
import random
import math
import time

# Инициализация Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Зомби Апокалипсис Pro")
clock = pygame.time.Clock()

# Цвета (добавлены новые)
WHITE = (255, 255, 255) 
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
PINK = (255, 192, 203)
BROWN = (139, 69, 19)
DARK_RED = (139, 0, 0)
DARK_GREEN = (0, 100, 0)
GRAY = (128, 128, 128)
LIGHT_BLUE = (173, 216, 230)
DARK_BROWN = (101, 67, 33)
LIGHT_GREEN = (144, 238, 144)
DARK_GRAY = (64, 64, 64)
BLOOD_RED = (136, 8, 8)
ROTTEN_GREEN = (85, 107, 47)
DARK_BLUE = (0, 0, 139)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)

# Шрифты
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)
big_font = pygame.font.Font(None, 48)

# Состояния игры
MENU = 0
PLAYING = 1
GAME_OVER = 2
SHOP = 3
UPGRADES = 4
game_state = MENU

# Типы оружия
WEAPON_PISTOL = 0
WEAPON_SHOTGUN = 1
WEAPON_RIFLE = 2
WEAPON_MACHINEGUN = 3
WEAPON_ROCKET_LAUNCHER = 4
WEAPON_FLAMETHROWER = 5
WEAPON_LASER = 6
WEAPON_ELECTRO = 7

weapon_data = {
    WEAPON_PISTOL: {"name": "Пистолет", "damage": 25, "fire_rate": 20, "color": WHITE, "ammo": -1, "speed": 10,
                    "unlocked": True, "key": "1", "level": 1},
    WEAPON_SHOTGUN: {"name": "Дробовик", "damage": 15, "fire_rate": 60, "color": YELLOW, "ammo": 30, "speed": 8,
                     "unlocked": True, "key": "2", "level": 1},
    WEAPON_RIFLE: {"name": "Винтовка", "damage": 40, "fire_rate": 35, "color": PURPLE, "ammo": 50, "speed": 15,
                   "unlocked": False, "key": "3", "level": 1},
    WEAPON_MACHINEGUN: {"name": "Пулемет", "damage": 8, "fire_rate": 5, "color": ORANGE, "ammo": 100, "speed": 12,
                        "unlocked": False, "key": "4", "level": 1},
    WEAPON_ROCKET_LAUNCHER: {"name": "Ракетница", "damage": 80, "fire_rate": 90, "color": RED, "ammo": 10, "speed": 6,
                             "unlocked": False, "explosion_radius": 80, "key": "5", "level": 1},
    WEAPON_FLAMETHROWER: {"name": "Огнемет", "damage": 5, "fire_rate": 3, "color": ORANGE, "ammo": 100, "speed": 8,
                          "unlocked": False, "key": "6", "dot_damage": 2, "dot_duration": 60, "level": 1},
    WEAPON_LASER: {"name": "Лазер", "damage": 60, "fire_rate": 40, "color": CYAN, "ammo": 30, "speed": 20,
                   "unlocked": False, "key": "7", "piercing": True, "level": 1},
    WEAPON_ELECTRO: {"name": "Электро-пушка", "damage": 30, "fire_rate": 25, "color": (0, 255, 255), "ammo": 40,
                     "speed": 15, "unlocked": False, "key": "8", "chain_lightning": True, "level": 1}
}

# Магазин
shop_items = {
    "health": {"name": "Аптечка", "cost": 50, "description": "+30 HP", "key": "1"},
    "ammo": {"name": "Патроны", "cost": 30, "description": "+20 патронов", "key": "2"},
    "rifle": {"name": "Винтовка", "cost": 150, "description": "Открывает винтовку", "key": "3"},
    "machinegun": {"name": "Пулемет", "cost": 250, "description": "Открывает пулемет", "key": "4"},
    "rocket_launcher": {"name": "Ракетница", "cost": 400, "description": "Открывает ракетницу", "key": "5"},
    "flamethrower": {"name": "Огнемет", "cost": 300, "description": "Наносит доп. урон огнем", "key": "6"},
    "laser": {"name": "Лазерная винтовка", "cost": 500, "description": "Пробивает несколько целей", "key": "7"},
    "electro": {"name": "Электро-пушка", "cost": 600, "description": "Цепная молния", "key": "8"},
    "perk_health": {"name": "Улучшение здоровья", "cost": 200, "description": "+20 макс. HP", "key": "9"}
}

# Система улучшений
upgrade_items = {
    "damage": {"name": "Урон", "cost": 100, "description": "+10% урона", "key": "1", "max_level": 10},
    "fire_rate": {"name": "Скорострельность", "cost": 120, "description": "+5% скорости атаки", "key": "2",
                  "max_level": 10},
    "movement": {"name": "Скорость", "cost": 80, "description": "+5% скорости", "key": "3", "max_level": 10},
    "health_regen": {"name": "Регенерация", "cost": 150, "description": "+1 HP/сек", "key": "4", "max_level": 5},
    "critical": {"name": "Крит. удар", "cost": 200, "description": "+5% шанс крита", "key": "5", "max_level": 5}
}

# Игрок
player_x, player_y = WIDTH // 2, HEIGHT // 2
player_size = 30
player_speed = 5
player_health = 100
player_max_health = 100
player_kills = 0
current_weapon = WEAPON_PISTOL
weapon_cooldown = 0
player_ammo = {WEAPON_PISTOL: -1, WEAPON_SHOTGUN: 30, WEAPON_RIFLE: 0, WEAPON_MACHINEGUN: 0,
               WEAPON_ROCKET_LAUNCHER: 0, WEAPON_FLAMETHROWER: 0, WEAPON_LASER: 0, WEAPON_ELECTRO: 0}
player_score = 0
player_money = 0
player_start_time = time.time()
player_level = 1
player_experience = 0
experience_to_level = 100
player_upgrades = {
    "damage": 0,
    "fire_rate": 0,
    "movement": 0,
    "health_regen": 0,
    "critical": 0
}
player_critical_chance = 0
player_last_regen = time.time()

# Зомби
zombies = []
zombie_spawn_timer = 0
zombie_spawn_interval = 90

# Пули
projectiles = []

# Взрывы
explosions = []

# Частицы
particles = []

# Аптечки
medkits = []

# Вражеские пули
enemy_projectiles = []

# Система волн
wave = 1
wave_zombies = 0
wave_zombies_killed = 0
wave_complete = False
wave_timer = 0

# Эффекты
effects = []


# Новые функции
def get_weapon_damage(weapon_id):
    base_damage = weapon_data[weapon_id]["damage"]
    damage_multiplier = 1 + player_upgrades["damage"] * 0.1
    # Урон увеличивается с уровнем оружия
    level_multiplier = 1 + (weapon_data[weapon_id]["level"] - 1) * 0.2
    return int(base_damage * damage_multiplier * level_multiplier)


def get_player_speed():
    return player_speed * (1 + player_upgrades["movement"] * 0.05)


def check_critical():
    return random.random() < (player_critical_chance + player_upgrades["critical"] * 0.05)


def add_experience(amount):
    global player_experience, player_level, experience_to_level
    player_experience += amount
    if player_experience >= experience_to_level:
        player_level += 1
        player_experience -= experience_to_level
        experience_to_level = int(experience_to_level * 1.5)
        return True
    return False


def create_effect(x, y, effect_type, duration=30):
    effects.append({
        "x": x,
        "y": y,
        "type": effect_type,
        "duration": duration,
        "max_duration": duration
    })


def update_effects():
    for effect in effects[:]:
        effect["duration"] -= 1
        if effect["duration"] <= 0:
            effects.remove(effect)


def draw_effects():
    for effect in effects:
        alpha = int(255 * (effect["duration"] / effect["max_duration"]))
        if effect["type"] == "level_up":
            color = (*GOLD, alpha)
            size = 20 + (10 * (1 - effect["duration"] / effect["max_duration"]))
            surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surf, color, (size, size), size)
            screen.blit(surf, (effect["x"] - size, effect["y"] - size))


def upgrade_weapon(weapon_id):
    if weapon_data[weapon_id]["level"] < 5:  # Макс уровень оружия
        weapon_data[weapon_id]["level"] += 1
        return True
    return False


def buy_upgrade(upgrade_id):
    global player_money, player_critical_chance

    upgrade = upgrade_items[upgrade_id]

    if (player_money >= upgrade["cost"] and
            player_upgrades[upgrade_id] < upgrade["max_level"]):
        player_money -= upgrade["cost"]
        player_upgrades[upgrade_id] += 1
        return True
    return False


def buy_item(item_id):
    global player_money, player_health, player_ammo, player_max_health, player_speed

    item = shop_items[item_id]

    if player_money >= item["cost"]:
        player_money -= item["cost"]

        if item_id == "health":
            player_health = min(player_max_health, player_health + 30)
            return True
        elif item_id == "ammo":
            for weapon_id in [WEAPON_SHOTGUN, WEAPON_RIFLE, WEAPON_MACHINEGUN, WEAPON_ROCKET_LAUNCHER,
                              WEAPON_FLAMETHROWER, WEAPON_LASER, WEAPON_ELECTRO]:
                if weapon_data[weapon_id]["unlocked"]:
                    player_ammo[weapon_id] += 20
            return True
        elif item_id == "rifle":
            if not weapon_data[WEAPON_RIFLE]["unlocked"]:
                weapon_data[WEAPON_RIFLE]["unlocked"] = True
                player_ammo[WEAPON_RIFLE] = 50
                return True
        elif item_id == "machinegun":
            if not weapon_data[WEAPON_MACHINEGUN]["unlocked"]:
                weapon_data[WEAPON_MACHINEGUN]["unlocked"] = True
                player_ammo[WEAPON_MACHINEGUN] = 100
                return True
        elif item_id == "rocket_launcher":
            if not weapon_data[WEAPON_ROCKET_LAUNCHER]["unlocked"]:
                weapon_data[WEAPON_ROCKET_LAUNCHER]["unlocked"] = True
                player_ammo[WEAPON_ROCKET_LAUNCHER] = 10
                return True
        elif item_id == "flamethrower":
            if not weapon_data[WEAPON_FLAMETHROWER]["unlocked"]:
                weapon_data[WEAPON_FLAMETHROWER]["unlocked"] = True
                player_ammo[WEAPON_FLAMETHROWER] = 100
                return True
        elif item_id == "laser":
            if not weapon_data[WEAPON_LASER]["unlocked"]:
                weapon_data[WEAPON_LASER]["unlocked"] = True
                player_ammo[WEAPON_LASER] = 30
                return True
        elif item_id == "electro":
            if not weapon_data[WEAPON_ELECTRO]["unlocked"]:
                weapon_data[WEAPON_ELECTRO]["unlocked"] = True
                player_ammo[WEAPON_ELECTRO] = 40
                return True
        elif item_id == "perk_health":
            player_max_health += 20
            player_health += 20
            return True

    return False


def start_new_wave():
    global wave, wave_zombies, wave_zombies_killed, wave_complete, wave_timer, zombie_spawn_interval
    wave += 1
    wave_zombies = 5 + wave * 3
    wave_zombies_killed = 0
    wave_complete = False
    wave_timer = 180
    zombie_spawn_interval = max(20, 90 - wave * 5)


def create_zombie():
    spawn_x = random.choice([-30, WIDTH + 30, random.randint(0, WIDTH)])
    spawn_y = random.choice([-30, HEIGHT + 30, random.randint(0, HEIGHT)])

    weights = [
        0.35 - wave * 0.02,
        0.2 + wave * 0.01,
        0.15 + wave * 0.01,
        0.1 + wave * 0.005,
        0.1 + wave * 0.005,
        0.1 + wave * 0.01,
    ]

    total = sum(weights)
    weights = [w / total for w in weights]

    zombie_type = random.choices([0, 1, 2, 3, 4, 5], weights=weights)[0]

    health_multiplier = 1 + (wave - 1) * 0.2
    speed_multiplier = 1 + (wave - 1) * 0.05

    if zombie_type == 0:
        zombies.append(
            [spawn_x, spawn_y, 20, int(25 * health_multiplier), 1.5 * speed_multiplier, ROTTEN_GREEN, 0, 0, 0])
    elif zombie_type == 1:
        zombies.append([spawn_x, spawn_y, 16, int(15 * health_multiplier), 2.5 * speed_multiplier, YELLOW, 1, 0, 0])
    elif zombie_type == 2:
        zombies.append([spawn_x, spawn_y, 30, int(60 * health_multiplier), 1.0 * speed_multiplier, DARK_RED, 2, 0, 0])
    elif zombie_type == 3:
        zombies.append([spawn_x, spawn_y, 18, int(20 * health_multiplier), 1.8 * speed_multiplier, PINK, 3, 0, 0])
    elif zombie_type == 4:
        zombies.append([spawn_x, spawn_y, 22, int(30 * health_multiplier), 1.2 * speed_multiplier, BROWN, 4, 0, 0])
    else:
        zombies.append([spawn_x, spawn_y, 18, int(35 * health_multiplier), 1.0 * speed_multiplier, LIGHT_BLUE, 5, 0, 0])


def create_bullet(target_x, target_y):
    weapon = weapon_data[current_weapon]

    if player_ammo[current_weapon] == 0:
        return

    if player_ammo[current_weapon] > 0:
        player_ammo[current_weapon] -= 1

    damage = get_weapon_damage(current_weapon)
    is_critical = check_critical()

    if is_critical:
        damage = int(damage * 1.5)
        create_effect(player_x, player_y, "critical")

    if current_weapon == WEAPON_SHOTGUN:
        for i in range(5):
            angle = math.atan2(target_y - player_y, target_x - player_x)
            spread = random.uniform(-0.3, 0.3)
            angle += spread
            dx = math.cos(angle)
            dy = math.sin(angle)
            projectiles.append([
                player_x, player_y,
                dx * weapon["speed"],
                dy * weapon["speed"],
                damage,
                weapon["color"],
                False,
                is_critical
            ])
    elif current_weapon == WEAPON_MACHINEGUN:
        for i in range(3):
            angle = math.atan2(target_y - player_y, target_x - player_x)
            spread = random.uniform(-0.1, 0.1)
            angle += spread
            dx = math.cos(angle)
            dy = math.sin(angle)
            projectiles.append([
                player_x, player_y,
                dx * weapon["speed"],
                dy * weapon["speed"],
                damage,
                weapon["color"],
                False,
                is_critical
            ])
    elif current_weapon == WEAPON_ROCKET_LAUNCHER:
        dx = target_x - player_x
        dy = target_y - player_y
        dist = max(1, math.sqrt(dx * dx + dy * dy))
        projectiles.append([
            player_x, player_y,
            dx / dist * weapon["speed"],
            dy / dist * weapon["speed"],
            damage,
            weapon["color"],
            True,
            is_critical,
            weapon["explosion_radius"]
        ])
    elif current_weapon == WEAPON_FLAMETHROWER:
        for i in range(3):
            angle = math.atan2(target_y - player_y, target_x - player_x)
            spread = random.uniform(-0.2, 0.2)
            angle += spread
            dx = math.cos(angle)
            dy = math.sin(angle)
            projectiles.append([
                player_x, player_y,
                dx * weapon["speed"],
                dy * weapon["speed"],
                damage,
                weapon["color"],
                False,
                is_critical,
                "flame"
            ])
    else:
        dx = target_x - player_x
        dy = target_y - player_y
        dist = max(1, math.sqrt(dx * dx + dy * dy))
        projectiles.append([
            player_x, player_y,
            dx / dist * weapon["speed"],
            dy / dist * weapon["speed"],
            damage,
            weapon["color"],
            False,
            is_critical
        ])

    create_particle(player_x, player_y, weapon["color"])


def update_bullets():
    global player_kills, player_score, player_money, player_health, player_experience

    for bullet in projectiles[:]:
        bullet[0] += bullet[2]
        bullet[1] += bullet[3]

        if bullet[0] < -50 or bullet[0] > WIDTH + 50 or bullet[1] < -50 or bullet[1] > HEIGHT + 50:
            projectiles.remove(bullet)
            continue

        for zombie in zombies[:]:
            dist = math.sqrt((bullet[0] - zombie[0]) ** 2 + (bullet[1] - zombie[1]) ** 2)
            if dist < zombie[2] + 3:
                actual_damage = bullet[4]

                # Критический удар
                if bullet[7]:
                    actual_damage = int(actual_damage * 1.5)
                    create_effect(zombie[0], zombie[1], "critical")

                zombie[3] -= actual_damage
                create_particle(zombie[0], zombie[1], zombie[5])

                # Эффект огня
                if len(bullet) > 8 and bullet[8] == "flame":
                    zombie.append({"effect": "burn", "duration": 60, "damage": 2})

                if len(bullet) > 6 and bullet[6]:
                    create_explosion(bullet[0], bullet[1], bullet[8], bullet[4])
                    projectiles.remove(bullet)
                    break

                if zombie[3] <= 0:
                    money_gain = 5
                    exp_gain = 10
                    if zombie[6] == 1:
                        money_gain = 8
                        exp_gain = 15
                    elif zombie[6] == 2:
                        money_gain = 15
                        exp_gain = 25
                    elif zombie[6] == 3:
                        money_gain = 12
                        exp_gain = 20
                    elif zombie[6] == 4:
                        money_gain = 20
                        exp_gain = 30
                    elif zombie[6] == 5:
                        money_gain = 25
                        exp_gain = 35

                    player_score += 10
                    player_money += money_gain
                    player_kills += 1

                    if add_experience(exp_gain):
                        create_effect(player_x, player_y, "level_up")

                    create_particle(zombie[0], zombie[1], RED)

                    if random.random() < 0.2:
                        medkits.append([zombie[0], zombie[1], 12, GREEN])

                    zombies.remove(zombie)

                if not (len(bullet) > 6 and bullet[6]):
                    projectiles.remove(bullet)
                break


def update_zombies():
    global player_health

    for zombie in zombies:
        # Обновление эффектов
        for effect in zombie[8:]:
            if isinstance(effect, dict) and effect["effect"] == "burn":
                effect["duration"] -= 1
                if effect["duration"] % 20 == 0:
                    zombie[3] -= effect["damage"]
                    create_particle(zombie[0], zombie[1], ORANGE)
                if effect["duration"] <= 0:
                    zombie.remove(effect)

        dx = player_x - zombie[0]
        dy = player_y - zombie[1]
        dist = max(1, math.sqrt(dx * dx + dy * dy))

        if zombie[6] == 5:  # Зомби-стрелок
            if dist < 200:
                zombie[0] -= dx / dist * zombie[4] * 0.7
                zombie[1] -= dy / dist * zombie[4] * 0.7
            else:
                zombie[0] += dx / dist * zombie[4]
                zombie[1] += dy / dist * zombie[4]

            zombie[8] += 1
            if zombie[8] >= 120:
                bullet_dx = dx / dist * 4
                bullet_dy = dy / dist * 4
                enemy_projectiles.append([
                    zombie[0], zombie[1],
                    bullet_dx, bullet_dy,
                    10,
                    LIGHT_BLUE
                ])
                zombie[8] = 0
                create_particle(zombie[0], zombie[1], LIGHT_BLUE)
        else:
            zombie[0] += dx / dist * zombie[4]
            zombie[1] += dy / dist * zombie[4]

        dist_to_player = math.sqrt((player_x - zombie[0]) ** 2 + (player_y - zombie[1]) ** 2)
        if dist_to_player < player_size + zombie[2]:
            player_health -= 0.5

            if zombie[6] == 3:
                player_health -= 0.3
            elif zombie[6] == 4:
                zombie[7] += 1
                if zombie[7] > 180:
                    create_explosion(zombie[0], zombie[1], 60, 40)
                    zombies.remove(zombie)
                    continue


def draw_ui():
    # Панель здоровья
    health_width = 200
    health_height = 20
    health_x = 10
    health_y = 10

    pygame.draw.rect(screen, DARK_GRAY, (health_x - 2, health_y - 2, health_width + 4, health_height + 4))
    pygame.draw.rect(screen, DARK_RED, (health_x, health_y, health_width, health_height))

    health_ratio = player_health / player_max_health
    if health_ratio > 0.6:
        health_color = GREEN
    elif health_ratio > 0.3:
        health_color = YELLOW
    else:
        health_color = RED

    pygame.draw.rect(screen, health_color, (health_x, health_y, health_width * health_ratio, health_height))
    pygame.draw.rect(screen, WHITE, (health_x, health_y, health_width, health_height), 2)

    health_text = small_font.render(f"HP: {int(player_health)}/{player_max_health}", True, WHITE)
    screen.blit(health_text, (health_x + health_width + 10, health_y))

    # Панель оружия
    weapon = weapon_data[current_weapon]
    weapon_text = font.render(f"{weapon['name']} Lvl.{weapon['level']}", True, weapon['color'])
    screen.blit(weapon_text, (health_x, health_y + health_height + 10))

    # Патроны
    if player_ammo[current_weapon] == -1:
        ammo_text = "∞"
    else:
        ammo_text = f"{player_ammo[current_weapon]}"

    ammo_display = small_font.render(f"Патроны: {ammo_text}", True, WHITE)
    screen.blit(ammo_display, (health_x, health_y + health_height + 40))

    # Счет, деньги, уровень
    info_text = small_font.render(f"Счет: {player_score} | Деньги: ${player_money} | Ур.{player_level}", True, WHITE)
    screen.blit(info_text, (health_x, health_y + health_height + 65))

    # Опыт
    exp_ratio = player_experience / experience_to_level
    exp_width = 150
    pygame.draw.rect(screen, DARK_GRAY, (health_x, health_y + health_height + 90, exp_width, 8))
    pygame.draw.rect(screen, BLUE, (health_x, health_y + health_height + 90, exp_width * exp_ratio, 8))
    exp_text = small_font.render(f"Опыт: {player_experience}/{experience_to_level}", True, WHITE)
    screen.blit(exp_text, (health_x + exp_width + 10, health_y + health_height + 85))

    # Волна
    wave_text = font.render(f"Волна: {wave}", True, ORANGE)
    screen.blit(wave_text, (WIDTH - wave_text.get_width() - 10, health_y))

    # Прогресс волны
    if not wave_complete:
        wave_progress = small_font.render(f"Зомби: {wave_zombies_killed}/{wave_zombies}", True, WHITE)
        screen.blit(wave_progress, (WIDTH - wave_progress.get_width() - 10, health_y + 30))
    else:
        next_wave = small_font.render(f"След. волна: {wave_timer // 60}", True, YELLOW)
        screen.blit(next_wave, (WIDTH - next_wave.get_width() - 10, health_y + 30))

    # Подсказки управления
    controls_text = small_font.render("1-8: оружие | B: магазин | U: улучшения", True, YELLOW)
    screen.blit(controls_text, (WIDTH - controls_text.get_width() - 10, HEIGHT - 30))


def draw_upgrades_menu():
    screen.fill((20, 50, 20))

    title = big_font.render("УЛУЧШЕНИЯ", True, GREEN)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 30))

    money_text = font.render(f"Ваши деньги: ${player_money}", True, YELLOW)
    screen.blit(money_text, (WIDTH // 2 - money_text.get_width() // 2, 80))

    y_pos = 140
    for upgrade_id, upgrade in upgrade_items.items():
        level = player_upgrades[upgrade_id]
        max_level = upgrade["max_level"]

        # Фон улучшения
        bg_color = (50, 80, 50) if level < max_level else (80, 80, 80)
        pygame.draw.rect(screen, bg_color, (100, y_pos, WIDTH - 200, 60), border_radius=8)
        pygame.draw.rect(screen, WHITE, (100, y_pos, WIDTH - 200, 60), 2, border_radius=8)

        # Название и уровень
        name_text = font.render(f"{upgrade['name']} (Ур. {level}/{max_level})", True, WHITE)
        screen.blit(name_text, (120, y_pos + 5))

        # Описание
        desc_text = small_font.render(upgrade['description'], True, LIGHT_GREEN)
        screen.blit(desc_text, (120, y_pos + 30))

        # Цена
        if level < max_level:
            cost_text = font.render(f"${upgrade['cost']}", True, YELLOW)
            screen.blit(cost_text, (WIDTH - 150, y_pos + 15))

            # Клавиша
            key_text = small_font.render(f"Нажмите {upgrade['key']}", True, CYAN)
            screen.blit(key_text, (WIDTH - 150, y_pos + 40))
        else:
            max_text = font.render("МАКС.", True, GOLD)
            screen.blit(max_text, (WIDTH - 150, y_pos + 20))

        y_pos += 70

    # Подсказка выхода
    back_text = font.render("Нажмите U для выхода", True, WHITE)
    screen.blit(back_text, (WIDTH // 2 - back_text.get_width() // 2, HEIGHT - 40))


def reset_game():
    global player_x, player_y, player_health, player_max_health, player_kills, current_weapon
    global weapon_cooldown, zombies, projectiles, particles, medkits, player_score, player_money
    global player_start_time, explosions, enemy_projectiles, wave, wave_zombies, wave_zombies_killed
    global wave_complete, wave_timer, player_level, player_experience, experience_to_level
    global player_upgrades, player_critical_chance, player_last_regen, effects
    global player_money
    # ... другой код ...
    player_money = 100000
    player_x, player_y = WIDTH // 2, HEIGHT // 2
    player_health = 100
    player_max_health = 100
    player_kills = 0
    current_weapon = WEAPON_PISTOL
    weapon_cooldown = 0
    player_ammo = {WEAPON_PISTOL: -1, WEAPON_SHOTGUN: 30, WEAPON_RIFLE: 0, WEAPON_MACHINEGUN: 0,
                   WEAPON_ROCKET_LAUNCHER: 0, WEAPON_FLAMETHROWER: 0, WEAPON_LASER: 0, WEAPON_ELECTRO: 0}
    player_score = 0
    player_money = 0
    player_start_time = time.time()
    player_level = 1
    player_experience = 0
    experience_to_level = 100
    player_upgrades = {"damage": 0, "fire_rate": 0, "movement": 0, "health_regen": 0, "critical": 0}
    player_critical_chance = 0
    player_last_regen = time.time()

    zombies.clear()
    projectiles.clear()
    particles.clear()
    medkits.clear()
    explosions.clear()
    enemy_projectiles.clear()
    effects.clear()

    wave = 1
    wave_zombies = 5 + wave * 3
    wave_zombies_killed = 0
    wave_complete = False
    wave_timer = 0

    # Сброс оружия
    for weapon in weapon_data.values():
        if weapon["name"] != "Пистолет" and weapon["name"] != "Дробовик":
            weapon["unlocked"] = False
            weapon["level"] = 1


# Основная игровая петля
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = True


            # Добавляем недостающие функции и дорабатываем основной цикл

            def create_particle(x, y, color, is_flame=False):
                if is_flame:
                    particles.append([
                        x, y,
                        random.uniform(-3, 3),
                        random.uniform(-3, 3),
                        random.choice([ORANGE, RED, YELLOW]),
                        random.randint(20, 40),
                        True  # Флаг для частиц огня
                    ])
                else:
                    particles.append([
                        x, y,
                        random.uniform(-2, 2),
                        random.uniform(-2, 2),
                        color,
                        random.randint(10, 30)
                    ])


            def create_explosion(x, y, radius, damage):
                explosions.append([x, y, radius, damage, 30])
                # Создаем частицы взрыва
                for _ in range(20):
                    create_particle(x, y, random.choice([ORANGE, RED, YELLOW]))


            def update_explosions():
                global player_kills, player_score, player_money, player_health, player_experience

                for explosion in explosions[:]:
                    explosion[4] -= 1

                    # Взрыв наносит урон игроку
                    dist_to_player = math.sqrt((player_x - explosion[0]) ** 2 + (player_y - explosion[1]) ** 2)
                    if dist_to_player < explosion[2] + player_size:
                        player_health -= explosion[3] // 2

                    # Взрыв наносит урон зомби
                    for zombie in zombies[:]:
                        dist = math.sqrt((zombie[0] - explosion[0]) ** 2 + (zombie[1] - explosion[1]) ** 2)
                        if dist < explosion[2] + zombie[2]:
                            zombie[3] -= explosion[3]

                            if zombie[3] <= 0:
                                money_gain = 5
                                exp_gain = 10
                                if zombie[6] == 1:
                                    money_gain = 8
                                    exp_gain = 15
                                elif zombie[6] == 2:
                                    money_gain = 15
                                    exp_gain = 25
                                elif zombie[6] == 3:
                                    money_gain = 12
                                    exp_gain = 20
                                elif zombie[6] == 4:
                                    money_gain = 20
                                    exp_gain = 30
                                elif zombie[6] == 5:
                                    money_gain = 25
                                    exp_gain = 35

                                player_score += 10
                                player_money += money_gain
                                player_kills += 1

                                if add_experience(exp_gain):
                                    create_effect(player_x, player_y, "level_up")

                                create_particle(zombie[0], zombie[1], RED)

                                if random.random() < 0.2:
                                    medkits.append([zombie[0], zombie[1], 12, GREEN])

                                zombies.remove(zombie)

                    if explosion[4] <= 0:
                        explosions.remove(explosion)


            def draw_explosions():
                for explosion in explosions:
                    radius = explosion[2] * (explosion[4] / 30)
                    alpha = min(255, explosion[4] * 8)

                    surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                    pygame.draw.circle(surf, (255, 100, 0, alpha), (radius, radius), radius)
                    screen.blit(surf, (explosion[0] - radius, explosion[1] - radius))

                    outer_radius = radius + 10
                    surf2 = pygame.Surface((outer_radius * 2, outer_radius * 2), pygame.SRCALPHA)
                    pygame.draw.circle(surf2, (255, 255, 0, alpha // 2), (outer_radius, outer_radius), outer_radius, 3)
                    screen.blit(surf2, (explosion[0] - outer_radius, explosion[1] - outer_radius))


            def update_particles():
                for particle in particles[:]:
                    particle[0] += particle[2]
                    particle[1] += particle[3]
                    particle[5] -= 1
                    if particle[5] <= 0:
                        particles.remove(particle)


            def draw_particles():
                for particle in particles:
                    if len(particle) > 6 and particle[6]:  # Частица огня
                        size = max(1, particle[5] // 8)
                        alpha = min(255, particle[5] * 6)
                        surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                        pygame.draw.circle(surf, (*particle[4], alpha), (size, size), size)
                        screen.blit(surf, (int(particle[0] - size), int(particle[1] - size)))
                    else:
                        size = max(1, particle[5] // 5)
                        pygame.draw.circle(screen, particle[4], (int(particle[0]), int(particle[1])), size)


            def update_enemy_bullets():
                global player_health

                for bullet in enemy_projectiles[:]:
                    bullet[0] += bullet[2]
                    bullet[1] += bullet[3]

                    if bullet[0] < -50 or bullet[0] > WIDTH + 50 or bullet[1] < -50 or bullet[1] > HEIGHT + 50:
                        enemy_projectiles.remove(bullet)
                        continue

                    dist = math.sqrt((bullet[0] - player_x) ** 2 + (bullet[1] - player_y) ** 2)
                    if dist < player_size + 3:
                        player_health -= bullet[4]
                        create_particle(player_x, player_y, RED)
                        enemy_projectiles.remove(bullet)


            def draw_player():
                # Тело игрока
                pygame.draw.circle(screen, LIGHT_GREEN, (player_x, player_y), player_size)
                pygame.draw.circle(screen, DARK_GREEN, (player_x, player_y), player_size, 3)

                # Бронежилет/одежда
                pygame.draw.ellipse(screen, BLUE, (player_x - 25, player_y - 15, 50, 25))
                pygame.draw.ellipse(screen, DARK_BLUE, (player_x - 25, player_y - 15, 50, 25), 2)

                # Голова
                head_radius = player_size - 8
                pygame.draw.circle(screen, (255, 220, 177), (player_x, player_y - 10), head_radius)

                # Волосы
                pygame.draw.arc(screen, BROWN, (player_x - head_radius, player_y - head_radius - 15,
                                                head_radius * 2, head_radius), 3.14, 6.28, 3)

                # Глаза - смотрят в сторону курсора
                mouse_x, mouse_y = pygame.mouse.get_pos()
                angle = math.atan2(mouse_y - (player_y - 10), mouse_x - player_x)
                eye_offset_x = math.cos(angle) * 3
                eye_offset_y = math.sin(angle) * 3

                # Белки глаз
                pygame.draw.circle(screen, WHITE, (player_x - 6, player_y - 12), 5)
                pygame.draw.circle(screen, WHITE, (player_x + 6, player_y - 12), 5)

                # Зрачки
                pygame.draw.circle(screen, BLACK, (player_x - 6 + eye_offset_x, player_y - 12 + eye_offset_y), 2)
                pygame.draw.circle(screen, BLACK, (player_x + 6 + eye_offset_x, player_y - 12 + eye_offset_y), 2)

                # Рот - выражение решимости
                pygame.draw.arc(screen, BLACK, (player_x - 5, player_y - 5, 10, 8), 0.2, 2.94, 2)

                # Оружие в руках
                weapon_length = 25
                end_x = player_x + math.cos(angle) * weapon_length
                end_y = player_y - 5 + math.sin(angle) * weapon_length

                # Рука
                pygame.draw.line(screen, (255, 220, 177), (player_x - 8, player_y),
                                 (player_x + math.cos(angle) * 15, player_y - 5 + math.sin(angle) * 15), 4)

                # Оружие
                weapon_color = weapon_data[current_weapon]["color"]
                pygame.draw.line(screen, DARK_GRAY, (player_x, player_y - 5), (end_x, end_y), 4)
                pygame.draw.circle(screen, weapon_color, (player_x, player_y - 5), 3)


            def update_player():
                global player_health, player_last_regen

                # Сбор аптечек
                for medkit in medkits[:]:
                    dist = math.sqrt((player_x - medkit[0]) ** 2 + (player_y - medkit[1]) ** 2)
                    if dist < player_size + medkit[2]:
                        player_health = min(player_max_health, player_health + 20)
                        medkits.remove(medkit)
                        create_particle(medkit[0], medkit[1], GREEN)

                # Регенерация здоровья
                current_time = time.time()
                if current_time - player_last_regen >= 1.0:  # Каждую секунду
                    if player_upgrades["health_regen"] > 0:
                        player_health = min(player_max_health, player_health + player_upgrades["health_regen"])
                    player_last_regen = current_time


            def draw_zombies():
                for zombie in zombies:
                    x, y, size, health, speed, base_color, ztype = zombie[0], zombie[1], zombie[2], zombie[3], zombie[
                        4], zombie[5], zombie[6]

                    # Определяем основной цвет в зависимости от типа
                    if ztype == 0:
                        body_color = ROTTEN_GREEN
                        clothes_color = DARK_GREEN
                    elif ztype == 1:
                        body_color = (200, 200, 0)
                        clothes_color = (150, 150, 0)
                    elif ztype == 2:
                        body_color = DARK_RED
                        clothes_color = (100, 0, 0)
                    elif ztype == 3:
                        body_color = (255, 150, 200)
                        clothes_color = (200, 100, 150)
                    elif ztype == 4:
                        body_color = BROWN
                        clothes_color = DARK_BROWN
                    else:
                        body_color = LIGHT_BLUE
                        clothes_color = BLUE

                    # Эффекты мигания
                    timer = zombie[7] if len(zombie) > 7 else 0
                    shoot_timer = zombie[8] if len(zombie) > 8 else 0

                    if ztype == 3 and pygame.time.get_ticks() % 500 < 250:
                        body_color = CYAN
                    elif ztype == 4 and timer > 120 and pygame.time.get_ticks() % 200 < 100:
                        body_color = DARK_RED
                    elif ztype == 5 and shoot_timer > 100 and pygame.time.get_ticks() % 100 < 50:
                        body_color = BLUE

                    # Эффект горения
                    is_burning = False
                    for effect in zombie[8:]:
                        if isinstance(effect, dict) and effect["effect"] == "burn":
                            is_burning = True
                            if pygame.time.get_ticks() % 200 < 100:
                                body_color = ORANGE
                            break

                    # Тело зомби
                    pygame.draw.circle(screen, body_color, (x, y), size)
                    pygame.draw.circle(screen, clothes_color, (x, y), size, 3)

                    # Голова
                    head_radius = size - 5
                    head_color = (150, 120, 90)
                    pygame.draw.circle(screen, head_color, (x, y - 8), head_radius)

                    # Раны и кровь
                    for i in range(3):
                        wound_x = x + random.randint(-8, 8)
                        wound_y = y - 8 + random.randint(-5, 5)
                        pygame.draw.circle(screen, BLOOD_RED, (wound_x, wound_y), 2)

                    # Глаза
                    eye_color = RED
                    pygame.draw.circle(screen, eye_color, (x - 4, y - 10), 3)
                    pygame.draw.circle(screen, eye_color, (x + 4, y - 10), 3)
                    pygame.draw.circle(screen, BLACK, (x - 4, y - 10), 1)
                    pygame.draw.circle(screen, BLACK, (x + 4, y - 10), 1)

                    # Рот
                    pygame.draw.ellipse(screen, BLACK, (x - 6, y - 3, 12, 8))
                    for i in range(3):
                        pygame.draw.rect(screen, WHITE, (x - 5 + i * 4, y - 3, 2, 3))

                    # Руки
                    arm_angle = math.atan2(player_y - y, player_x - x)
                    left_arm_x = x + math.cos(arm_angle + 0.5) * (size + 5)
                    left_arm_y = y + math.sin(arm_angle + 0.5) * (size + 5)
                    right_arm_x = x + math.cos(arm_angle - 0.5) * (size + 5)
                    right_arm_y = y + math.sin(arm_angle - 0.5) * (size + 5)

                    pygame.draw.line(screen, body_color, (x - 3, y), (left_arm_x, left_arm_y), 4)
                    pygame.draw.line(screen, body_color, (x + 3, y), (right_arm_x, right_arm_y), 4)

                    # Особые элементы
                    if ztype == 4:
                        pygame.draw.rect(screen, RED, (x - 4, y - size - 5, 8, 12))
                        if timer > 120:
                            pygame.draw.line(screen, ORANGE, (x, y - size - 5), (x, y - size - 10), 2)
                    elif ztype == 5:
                        weapon_end_x = x + math.cos(arm_angle) * (size + 15)
                        weapon_end_y = y + math.sin(arm_angle) * (size + 15)
                        pygame.draw.line(screen, DARK_GRAY, (right_arm_x, right_arm_y), (weapon_end_x, weapon_end_y), 3)

                    # Полоска здоровья зомби
                    if health < zombie[3]:  # Показываем только если получил урон
                        health_ratio = health / zombie[3]
                        health_width = size * 2
                        pygame.draw.rect(screen, DARK_RED, (x - size, y - size - 10, health_width, 4))
                        pygame.draw.rect(screen, GREEN, (x - size, y - size - 10, health_width * health_ratio, 4))


            def draw_medkits():
                for medkit in medkits:
                    x, y, size, color = medkit
                    pygame.draw.rect(screen, color, (x - size, y - size, size * 2, size * 1.5))
                    pygame.draw.rect(screen, WHITE, (x - size, y - size, size * 2, size * 1.5), 2)
                    cross_color = RED
                    pygame.draw.rect(screen, cross_color, (x - size // 2, y - size, size, size * 1.5))
                    pygame.draw.rect(screen, cross_color, (x - size, y - size // 3, size * 2, size // 1.5))


            def draw_menu():
                screen.fill((30, 30, 60))
                title_text = "ЗОМБИ АПОКАЛИПСИС PRO"
                title = big_font.render(title_text, True, RED)
                screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))

                subtitle = small_font.render("Выживай как можно дольше!", True, YELLOW)
                screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 160))

                # Кнопка начала игры
                pygame.draw.rect(screen, GREEN, (WIDTH // 2 - 100, 220, 200, 50), border_radius=10)
                pygame.draw.rect(screen, DARK_GREEN, (WIDTH // 2 - 100, 220, 200, 50), 3, border_radius=10)
                start_text = font.render("НАЧАТЬ ИГРУ", True, BLACK)
                screen.blit(start_text, (WIDTH // 2 - start_text.get_width() // 2, 235))

                controls_title = font.render("Управление:", True, CYAN)
                screen.blit(controls_title, (WIDTH // 2 - controls_title.get_width() // 2, 300))

                controls = [
                    "WASD - движение",
                    "ЛКМ - стрельба",
                    "1-8 - смена оружия",
                    "B - магазин",
                    "U - улучшения",
                    "ESC - выход"
                ]

                for i, control in enumerate(controls):
                    control_text = small_font.render(control, True, WHITE)
                    screen.blit(control_text, (WIDTH // 2 - control_text.get_width() // 2, 340 + i * 25))

                # Информация о новых функциях
                new_features = font.render("Новые возможности:", True, ORANGE)
                screen.blit(new_features, (WIDTH // 2 - new_features.get_width() // 2, 480))

                features = [
                    "Система уровней и опыта",
                    "Улучшения характеристик",
                    "Новое оружие",
                    "Критические удары",
                    "Эффекты горения"
                ]

                for i, feature in enumerate(features):
                    feature_text = small_font.render(feature, True, LIGHT_GREEN)
                    screen.blit(feature_text, (WIDTH // 2 - feature_text.get_width() // 2, 510 + i * 20))


            def draw_game_over():
                screen.fill((40, 0, 0))
                title = big_font.render("ИГРА ОКОНЧЕНА", True, RED)
                screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))

                survival_time = int(time.time() - player_start_time)
                minutes = survival_time // 60
                seconds = survival_time % 60

                stats = [
                    f"Убито зомби: {player_kills}",
                    f"Счет: {player_score}",
                    f"Деньги: ${player_money}",
                    f"Достигнутый уровень: {player_level}",
                    f"Время выживания: {minutes:02d}:{seconds:02d}",
                    f"Пройдено волн: {wave - 1}"
                ]

                for i, stat in enumerate(stats):
                    stat_text = font.render(stat, True, WHITE)
                    screen.blit(stat_text, (WIDTH // 2 - stat_text.get_width() // 2, 180 + i * 40))

                pygame.draw.rect(screen, GREEN, (WIDTH // 2 - 100, 420, 200, 50), border_radius=10)
                pygame.draw.rect(screen, DARK_GREEN, (WIDTH // 2 - 100, 420, 200, 50), 3, border_radius=10)
                restart_text = font.render("ИГРАТЬ СНОВА", True, BLACK)
                screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 435))


            def draw_shop():
                screen.fill((20, 20, 50))
                title = big_font.render("МАГАЗИН", True, YELLOW)
                screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 30))

                money_text = font.render(f"Ваши деньги: ${player_money}", True, GREEN)
                screen.blit(money_text, (WIDTH // 2 - money_text.get_width() // 2, 80))

                items = list(shop_items.items())

                for i, (item_id, item) in enumerate(items):
                    y_pos = 140 + i * 70
                    can_afford = player_money >= item["cost"]
                    frame_color = GREEN if can_afford else RED
                    bg_color = (50, 50, 90) if can_afford else (70, 50, 50)

                    # Фон предмета
                    pygame.draw.rect(screen, bg_color, (50, y_pos, WIDTH - 100, 60), border_radius=8)
                    pygame.draw.rect(screen, frame_color, (50, y_pos, WIDTH - 100, 60), 2, border_radius=8)

                    # Название предмета
                    name_text = font.render(item["name"], True, WHITE)
                    screen.blit(name_text, (70, y_pos + 5))

                    # Цена
                    cost_color = YELLOW if can_afford else RED
                    cost_text = font.render(f"${item['cost']}", True, cost_color)
                    screen.blit(cost_text, (WIDTH - 120, y_pos + 5))

                    # Описание
                    desc_text = small_font.render(item["description"], True, LIGHT_GREEN)
                    screen.blit(desc_text, (70, y_pos + 30))

                    # Клавиша для покупки
                    key_text = small_font.render(f"Нажмите {item['key']} для покупки", True, CYAN)
                    screen.blit(key_text, (70, y_pos + 45))

                    # Отметка о уже купленном оружии
                    weapon_map = {
                        "rifle": WEAPON_RIFLE,
                        "machinegun": WEAPON_MACHINEGUN,
                        "rocket_launcher": WEAPON_ROCKET_LAUNCHER,
                        "flamethrower": WEAPON_FLAMETHROWER,
                        "laser": WEAPON_LASER,
                        "electro": WEAPON_ELECTRO
                    }

                    if item_id in weapon_map:
                        weapon_id = weapon_map[item_id]
                        if weapon_data[weapon_id]["unlocked"]:
                            bought_text = small_font.render("КУПЛЕНО", True, GREEN)
                            screen.blit(bought_text, (WIDTH - 150, y_pos + 30))

                # Подсказки
                back_text = font.render("Нажмите B для выхода из магазина", True, WHITE)
                screen.blit(back_text, (WIDTH // 2 - back_text.get_width() // 2, HEIGHT - 40))


            running = True
            while running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if game_state == MENU:
                            mouse_x, mouse_y = pygame.mouse.get_pos()
                            if WIDTH // 2 - 100 <= mouse_x <= WIDTH // 2 + 100 and 220 <= mouse_y <= 270:
                                reset_game()
                                game_state = PLAYING

                        elif game_state == PLAYING:
                            if event.button == 1 and weapon_cooldown <= 0:
                                target_x, target_y = pygame.mouse.get_pos()
                                create_bullet(target_x, target_y)
                                weapon_cooldown = weapon_data[current_weapon]["fire_rate"] * (
                                            1 - player_upgrades["fire_rate"] * 0.05)

                        elif game_state == GAME_OVER:
                            mouse_x, mouse_y = pygame.mouse.get_pos()
                            if WIDTH // 2 - 100 <= mouse_x <= WIDTH // 2 + 100 and 420 <= mouse_y <= 470:
                                reset_game()
                                game_state = PLAYING

                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            if game_state in [SHOP, UPGRADES]:
                                game_state = PLAYING
                            else:
                                running = False

                        if game_state == PLAYING:
                            if event.key == pygame.K_1:
                                current_weapon = WEAPON_PISTOL
                            elif event.key == pygame.K_2 and weapon_data[WEAPON_SHOTGUN]["unlocked"]:
                                current_weapon = WEAPON_SHOTGUN
                            elif event.key == pygame.K_3 and weapon_data[WEAPON_RIFLE]["unlocked"]:
                                current_weapon = WEAPON_RIFLE
                            elif event.key == pygame.K_4 and weapon_data[WEAPON_MACHINEGUN]["unlocked"]:
                                current_weapon = WEAPON_MACHINEGUN
                            elif event.key == pygame.K_5 and weapon_data[WEAPON_ROCKET_LAUNCHER]["unlocked"]:
                                current_weapon = WEAPON_ROCKET_LAUNCHER
                            elif event.key == pygame.K_6 and weapon_data[WEAPON_FLAMETHROWER]["unlocked"]:
                                current_weapon = WEAPON_FLAMETHROWER
                            elif event.key == pygame.K_7 and weapon_data[WEAPON_LASER]["unlocked"]:
                                current_weapon = WEAPON_LASER
                            elif event.key == pygame.K_8 and weapon_data[WEAPON_ELECTRO]["unlocked"]:
                                current_weapon = WEAPON_ELECTRO
                            elif event.key == pygame.K_b:
                                game_state = SHOP
                            elif event.key == pygame.K_u:
                                game_state = UPGRADES

                        elif game_state == SHOP:
                            if event.key == pygame.K_b:
                                game_state = PLAYING
                            elif event.key == pygame.K_1:
                                if buy_item("health"):
                                    print("Куплена аптечка!")
                            elif event.key == pygame.K_2:
                                if buy_item("ammo"):
                                    print("Куплены патроны!")
                            elif event.key == pygame.K_3:
                                if buy_item("rifle"):
                                    print("Винтовка разблокирована!")
                            elif event.key == pygame.K_4:
                                if buy_item("machinegun"):
                                    print("Пулемет разблокирован!")
                            elif event.key == pygame.K_5:
                                if buy_item("rocket_launcher"):
                                    print("Ракетница разблокирована!")
                            elif event.key == pygame.K_6:
                                if buy_item("flamethrower"):
                                    print("Огнемет разблокирован!")
                            elif event.key == pygame.K_7:
                                if buy_item("laser"):
                                    print("Лазерная винтовка разблокирована!")
                            elif event.key == pygame.K_8:
                                if buy_item("electro"):
                                    print("Электро-пушка разблокирована!")
                            elif event.key == pygame.K_9:
                                if buy_item("perk_health"):
                                    print("Улучшение здоровья куплено!")

                        elif game_state == UPGRADES:
                            if event.key == pygame.K_u:
                                game_state = PLAYING
                            elif event.key == pygame.K_1:
                                if buy_upgrade("damage"):
                                    print("Урон улучшен!")
                            elif event.key == pygame.K_2:
                                if buy_upgrade("fire_rate"):
                                    print("Скорострельность улучшена!")
                            elif event.key == pygame.K_3:
                                if buy_upgrade("movement"):
                                    print("Скорость улучшена!")
                            elif event.key == pygame.K_4:
                                if buy_upgrade("health_regen"):
                                    print("Регенерация улучшена!")
                            elif event.key == pygame.K_5:
                                if buy_upgrade("critical"):
                                    print("Шанс крита улучшен!")

                if game_state == PLAYING:
                    # Движение игрока
                    keys = pygame.key.get_pressed()
                    current_speed = get_player_speed()

                    if keys[pygame.K_w]:
                        player_y -= current_speed
                    if keys[pygame.K_s]:
                        player_y += current_speed
                    if keys[pygame.K_a]:
                        player_x -= current_speed
                    if keys[pygame.K_d]:
                        player_x += current_speed

                    player_x = max(player_size, min(WIDTH - player_size, player_x))
                    player_y = max(player_size, min(HEIGHT - player_size, player_y))

                    # Охлаждение оружия
                    if weapon_cooldown > 0:
                        weapon_cooldown -= 1

                    # Система волн
                    if wave_complete:
                        wave_timer -= 1
                        if wave_timer <= 0:
                            start_new_wave()
                    else:
                        if wave_zombies_killed >= wave_zombies and len(zombies) == 0:
                            wave_complete = True
                            player_money += wave * 25
                            player_score += wave * 100
                            if add_experience(wave * 20):
                                create_effect(player_x, player_y, "level_up")

                    # Спавн зомби
                    if not wave_complete and len(zombies) < min(10 + wave, 30) and wave_zombies_killed + len(
                            zombies) < wave_zombies:
                        zombie_spawn_timer += 1
                        if zombie_spawn_timer >= zombie_spawn_interval:
                            create_zombie()
                            zombie_spawn_timer = 0

                    # Обновление объектов
                    update_zombies()
                    update_bullets()
                    update_enemy_bullets()
                    update_explosions()
                    update_player()
                    update_particles()
                    update_effects()

                    # Проверка смерти игрока
                    if player_health <= 0:
                        game_state = GAME_OVER

                # Отрисовка
                screen.fill((40, 40, 80))

                if game_state == MENU:
                    draw_menu()
                elif game_state == PLAYING:
                    # Отрисовка игровых объектов
                    draw_medkits()
                    draw_zombies()

                    # Отрисовка пуль игрока
                    for bullet in projectiles:
                        if len(bullet) > 6 and bullet[6]:  # Взрывной снаряд
                            pygame.draw.circle(screen, YELLOW, (int(bullet[0]), int(bullet[1])), 5)
                            pygame.draw.circle(screen, RED, (int(bullet[0]), int(bullet[1])), 3)
                            # След от ракеты
                            for i in range(3):
                                create_particle(bullet[0], bullet[1], ORANGE)
                        else:
                            bullet_color = bullet[5]
                            if bullet[7]:  # Критический удар
                                bullet_color = GOLD
                            pygame.draw.circle(screen, bullet_color, (int(bullet[0]), int(bullet[1])), 3)

                    # Отрисовка вражеских пуль
                    for bullet in enemy_projectiles:
                        pygame.draw.circle(screen, bullet[5], (int(bullet[0]), int(bullet[1])), 3)

                    draw_explosions()
                    draw_particles()
                    draw_effects()
                    draw_player()
                    draw_ui()

                elif game_state == GAME_OVER:
                    draw_game_over()
                elif game_state == SHOP:
                    draw_shop()
                elif game_state == UPGRADES:
                    draw_upgrades_menu()

                pygame.display.flip()
                clock.tick(60)

            pygame.quit()