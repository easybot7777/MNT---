import pygame
import random

# Инициализация Pygame
pygame.init()
WIDTH, HEIGHT = 1100, 700
game_time = 100
start_time = 0
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Пинг-понг PRO")
clock = pygame.time.Clock()

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)

# Настройки сложности (по умолчанию - средняя)
difficulty_settings = {
    "easy": {"paddle_speed": 8, "ai_speed": 5, "ball_speed": 5, "ai_error": 30},
    "medium": {"paddle_speed": 12, "ai_speed": 7, "ball_speed": 6, "ai_error": 20},
    "hard": {"paddle_speed": 16, "ai_speed": 9, "ball_speed": 7, "ai_error": 10}
}
current_difficulty = "medium"  # Текущая сложность


# Класс ракетки
class Paddle:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, 20, 120)
        self.speed = difficulty_settings[current_difficulty]["paddle_speed"]
        self.color = color

    def update_speed(self):
        self.speed = difficulty_settings[current_difficulty]["paddle_speed"]

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=10)
        glow = pygame.Surface((24, 124), pygame.SRCALPHA)
        pygame.draw.rect(glow, (*self.color, 50), (0, 0, 24, 124), border_radius=12)
        screen.blit(glow, (self.rect.x - 2, self.rect.y - 2))


# Класс мяча
class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2 - 10, HEIGHT // 2 - 10, 20, 20)
        self.speed_x = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
        self.speed_y = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
        self.color = WHITE

    def update_speed(self):
        base_speed = difficulty_settings[current_difficulty]["ball_speed"]
        self.speed_x = base_speed * (1 if self.speed_x > 0 else -1)
        self.speed_y = base_speed * (1 if self.speed_y > 0 else -1)

    def draw(self):
        pygame.draw.ellipse(screen, self.color, self.rect, 510)
        glow = pygame.Surface((24, 24), pygame.SRCALPHA)
        pygame.draw.ellipse(glow, (*self.color, 50), (0, 0, 24, 24))
        screen.blit(glow, (self.rect.x - 2, self.rect.y - 2))


# Создание объектов
player = Paddle(30, HEIGHT // 2 - 60, BLUE)
computer = Paddle(WIDTH - 50, HEIGHT // 2 - 60, RED)
ball = Ball()

# Игровые переменные
game_state = "menu"
player_score = 0
computer_score = 0
previous_mode = "single"
font_large = pygame.font.Font(None, 100)
font_medium = pygame.font.Font(None, 60)
font_small = pygame.font.Font(None, 40)


def show_text(text, y_offset=0, color=WHITE, font=font_medium):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (WIDTH // 2 - text_surface.get_width() // 2,
                               HEIGHT // 2 - text_surface.get_height() // 2 + y_offset))
    if game_state in ["single", "multi"]:
        time_left = max(0, game_time - (pygame.time.get_ticks() - start_time) // 1000)
        timer_text = font_medium.render(f"Время: {time_left}s", True, WHITE)
        screen.blit(timer_text, (WIDTH - 300, 20))

        # Показываем текущую сложность
        diff_text = font_small.render(f"Сложность: {current_difficulty.upper()}", True, YELLOW)
        screen.blit(diff_text, (20, 20))


def draw_tutorial():
    screen.fill(BLACK)

    # Заголовок
    title = font_large.render("ИНСТРУКЦИЯ", True, YELLOW)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 50))

    # Разделы инструкции
    sections = [
        ("УПРАВЛЕНИЕ:", [
            "Игрок 1 (синий): Стрелка ^ - вверх, Стрелка v - вниз (для одиночной игры)",
            "W - вверх, S - вниз (для мультиплеера)",
            "Игрок 2 (красный): Стрелка ВВЕРХ - вверх, Стрелка ВНИЗ - вниз",
            "R - перезапуск игры",
            "M - вернуться в меню"
         ]),
        ("РЕЖИМЫ ИГРЫ:", [
            "1 - Один игрок: против компьютера",
            "2 - Два игрока: с другом на одном компьютере",
            "3 - Инструкция по игре",
            "4 - Настройки сложности",
            "Побеждает тот, кто первым наберет 10 очков",
            f"Или у кого больше очков через {game_time} секунд"
        ])
    ]

    y_position = 150
    for section_title, items in sections:
        title_text = font_medium.render(section_title, True, GREEN)
        screen.blit(title_text, (50, y_position))
        y_position += 60

        for item in items:
            item_text = font_small.render(item, True, WHITE)
            screen.blit(item_text, (70, y_position))
            y_position += 35
        y_position += 20

    # Кнопка возврата
    back_text = font_small.render("Нажмите M для возврата в меню", True, (200, 200, 200))
    screen.blit(back_text, (WIDTH // 2 - back_text.get_width() // 2, HEIGHT - 30))


def draw_settings():
    screen.fill(BLACK)

    # Заголовок
    title = font_large.render("НАСТРОЙКИ СЛОЖНОСТИ", True, PURPLE)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 50))

    # Текущая сложность
    current_text = font_medium.render(f"Текущая: {current_difficulty.upper()}", True, YELLOW)
    screen.blit(current_text, (WIDTH // 2 - current_text.get_width() // 2, 130))

    # Опции сложности
    difficulties = [
        ("1 - ЛЕГКАЯ", "Медленные ракетки и мяч, ИИ часто ошибается", GREEN),
        ("2 - СРЕДНЯЯ", "Сбалансированная скорость, умеренный ИИ", BLUE),
        ("3 - СЛОЖНАЯ", "Быстрые ракетки и мяч, точный ИИ", RED)
    ]

    y_position = 200
    for key, description, color in difficulties:
        key_text = font_medium.render(key, True, color)
        screen.blit(key_text, (100, y_position))

        desc_text = font_small.render(description, True, WHITE)
        screen.blit(desc_text, (100, y_position + 50))

        y_position += 100

    # Статистика текущих настроек
    stats_y = 500
    stats = [
        f"Скорость ракеток: {difficulty_settings[current_difficulty]['paddle_speed']}",
        f"Скорость мяча: {difficulty_settings[current_difficulty]['ball_speed']}",
        f"Скорость ИИ: {difficulty_settings[current_difficulty]['ai_speed']}",
        f"Точность ИИ: {difficulty_settings[current_difficulty]['ai_error']}%"
    ]

    for stat in stats:
        stat_text = font_small.render(stat, True, WHITE)
        screen.blit(stat_text, (WIDTH // 2 - stat_text.get_width() // 2, stats_y))
        stats_y += 30

    # Кнопка возврата
    back_text = font_small.render("Нажмите M для возврата в меню", True, (200, 200, 200))
    screen.blit(back_text, (WIDTH // 2 - back_text.get_width() // 2, HEIGHT - 50))


# Главный игровой цикл
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_state == "menu":
                if event.key == pygame.K_1:
                    start_time = pygame.time.get_ticks()
                    game_state = "single"
                    previous_mode = "single"
                    player_score = 0
                    computer_score = 0
                    ball.rect.center = (WIDTH // 2, HEIGHT // 2)
                    player.rect.midleft = (30, HEIGHT // 2)
                    computer.rect.midright = (WIDTH - 50, HEIGHT // 2)
                    player.update_speed()
                    computer.update_speed()
                    ball.update_speed()
                elif event.key == pygame.K_2:
                    start_time = pygame.time.get_ticks()
                    game_state = "multi"
                    previous_mode = "multi"
                    player_score = 0
                    computer_score = 0
                    ball.rect.center = (WIDTH // 2, HEIGHT // 2)
                    player.rect.midleft = (30, HEIGHT // 2)
                    computer.rect.midright = (WIDTH - 50, HEIGHT // 2)
                    player.update_speed()
                    computer.update_speed()
                    ball.update_speed()
                elif event.key == pygame.K_3:
                    game_state = "tutorial"
                elif event.key == pygame.K_4:
                    game_state = "settings"

            elif game_state == "settings":
                if event.key == pygame.K_1:
                    current_difficulty = "easy"
                    player.update_speed()
                    computer.update_speed()
                    ball.update_speed()
                elif event.key == pygame.K_2:
                    current_difficulty = "medium"
                    player.update_speed()
                    computer.update_speed()
                    ball.update_speed()
                elif event.key == pygame.K_3:
                    current_difficulty = "hard"
                    player.update_speed()
                    computer.update_speed()
                    ball.update_speed()

            if event.key == pygame.K_r:
                ball.rect.center = (WIDTH // 2, HEIGHT // 2)
                ball.speed_x = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
                ball.speed_y = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
                player_score = 0
                computer_score = 0
                start_time = pygame.time.get_ticks()
                player.rect.midleft = (30, HEIGHT // 2)
                computer.rect.midright = (WIDTH - 50, HEIGHT // 2)

                if game_state == "game_over":
                    game_state = previous_mode

            if event.key == pygame.K_m:
                game_state = "menu"

    # Очистка экрана
    screen.fill(BLACK)
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 10))
    screen.blit(overlay, (0, 0))

    # Логика отображения
    if game_state == "menu":
        show_text("ПИНГ-ПОНГ PRO", -100, WHITE, font_large)
        show_text("1 - ОДИН ИГРОК", 30, BLUE)
        show_text("2 - ДВА ИГРОКА", 100, RED)
        show_text("3 - ИНСТРУКЦИЯ", 170, GREEN)
        show_text("4 - НАСТРОЙКИ", 240, PURPLE)
        show_text(f"Сложность: {current_difficulty.upper()}", 310, YELLOW, font_small)

    elif game_state == "tutorial":
        draw_tutorial()

    elif game_state == "settings":
        draw_settings()

    elif game_state in ["single", "multi"]:
        # Управление
        keys = pygame.key.get_pressed()
        if game_state == "single":
            if keys[pygame.K_UP] and player.rect.top > 0:
                player.rect.y -= player.speed
            if keys[pygame.K_DOWN] and player.rect.bottom < HEIGHT:
                player.rect.y += player.speed
        if game_state == "multi":
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w] and player.rect.top > 0:
                player.rect.y -= player.speed
            if keys[pygame.K_s] and player.rect.bottom < HEIGHT:
                player.rect.y += player.speed
            if keys[pygame.K_UP] and computer.rect.top > 0:
                computer.rect.y -= computer.speed
            if keys[pygame.K_DOWN] and computer.rect.bottom < HEIGHT:
                computer.rect.y += computer.speed
        else:
            if computer.rect.centery < ball.rect.centery - 20:
                computer.rect.y += 7
            elif computer.rect.centery > ball.rect.centery + 20:
                computer.rect.y -= 7
            else:
                # Улучшенный ИИ с учетом сложности
                error_margin = difficulty_settings[current_difficulty]["ai_error"]
                target_y = ball.rect.centery + random.randint(-error_margin, error_margin)

                if computer.rect.centery < target_y - 20:
                    computer.rect.y += difficulty_settings[current_difficulty]["ai_speed"]
                elif computer.rect.centery > target_y + 20:
                    computer.rect.y -= difficulty_settings[current_difficulty]["ai_speed"]

        # Движение мяча
        ball.rect.x += ball.speed_x
        ball.rect.y += ball.speed_y

        # Отскоки от стен
        if ball.rect.top <= 0 or ball.rect.bottom >= HEIGHT:
            ball.speed_y *= -1
            ball.color = random.choice([WHITE, RED, BLUE])

        # Отскоки от ракеток
        if ball.rect.colliderect(player.rect) and ball.speed_x < 0:
            ball.speed_x *= -1
            ball.speed_y += (ball.rect.centery - player.rect.centery) * 0.15
            ball.color = BLUE

        if ball.rect.colliderect(computer.rect) and ball.speed_x > 0:
            ball.speed_x *= -1
            ball.speed_y += (ball.rect.centery - computer.rect.centery) * 0.15
            ball.color = RED

        # Голы
        if ball.rect.left <= 0:
            computer_score += 1
            ball.rect.center = (WIDTH // 2, HEIGHT // 2)
            ball.speed_x = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
            ball.speed_y = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
        elif ball.rect.right >= WIDTH:
            player_score += 1
            ball.rect.center = (WIDTH // 2, HEIGHT // 2)
            ball.speed_x = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])
            ball.speed_y = difficulty_settings[current_difficulty]["ball_speed"] * random.choice([1, -1])

        # Отрисовка игры
        pygame.draw.rect(screen, (50, 50, 50), (WIDTH // 2 - 2, 0, 4, HEIGHT))
        player.draw()
        computer.draw()
        ball.draw()

        # Счет
        score_text = f"{player_score}   {computer_score}"
        show_text(score_text, -HEIGHT // 2 + 40, WHITE, font_large)

        # Конец игры
        current_time = (pygame.time.get_ticks() - start_time) // 1000
        if current_time >= game_time or player_score >= 10 or computer_score >= 10:
            game_state = "game_over"

    elif game_state == "game_over":
        if player_score > computer_score:
            winner = "ИГРОК 1"
        elif computer_score > player_score:
            winner = "ИГРОК 2"
        else:
            winner = "НИЧЬЯ!"

        show_text(f"ИГРА ОКОНЧЕНА!", -100, WHITE, font_large)
        show_text(f"ПОБЕДИТЕЛЬ: {winner}", 0, WHITE, font_large)
        show_text(f"СЧЁТ: {player_score}-{computer_score}", 65, WHITE, font_medium)
        show_text("R - НОВАЯ ИГРА", 120, (200, 200, 200))
        show_text("M - МЕНЮ", 180, (150, 150, 150))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()