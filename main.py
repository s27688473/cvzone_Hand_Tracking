import cv2
import pygame
import math
import random
import time

# 初始化 Pygame
pygame.init()

# 設置全螢幕
info = pygame.display.Info()
width, height = info.current_w, info.current_h
screen = pygame.display.set_mode((width, height), pygame.FULLSCREEN)
pygame.display.set_caption("音樂遊戲")

# 定義顏色
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
GRAY = (128, 138, 135)
BLACK = (0, 0, 0)

# 加載 GIF 圖片
def load_gif(filename):
    gif = pygame.image.load(filename).convert_alpha()
    return gif

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.life = 1.0

    def update(self, dt):
        self.x += self.vx
        self.y += self.vy
        self.life -= dt

    def draw(self, surface):
        if self.life > 0:
            pygame.draw.circle(surface, GREEN, (int(self.x), int(self.y)), 3)
            
# 定義音符
class Note:
    def __init__(self, angle):
        self.angle = angle
        self.radius = 50 * 1.3  # 從中心開始，放大1.3倍
        self.speed = 230  # 調整音符速度
        self.hit = False
        self.reached_border = False
        self.particles = []

    def update(self, dt):
        global health  # 在這裡引用全局變量health
        self.radius += self.speed * dt  # 音符向外移動
        if self.radius >= 280 * 1.3:  # 到達外邊邊框之前一點的範圍
            self.reached_border = True
        if self.radius > 320 * 1.3:  # 超過邊框後消失
            if not self.hit:  # 如果音符未被擊中
                health -= 1  # 扣除血量
                print(f"Missed! Health is now {health}")
            self.hit = True

        # 更新粒子
        for particle in self.particles:
            particle.update(dt)
        self.particles = [p for p in self.particles if p.life > 0]

    def draw(self, surface):
        if not self.hit:
            x = width // 2 + int(self.radius * math.cos(self.angle))
            y = height // 2 + int(self.radius * math.sin(self.angle))
            surface.blit(note_image, (x - note_image.get_width() // 2, y - note_image.get_height() // 2))  # 顯示音符圖片

        # 繪製粒子效果
        for particle in self.particles:
            particle.draw(surface)

    def check_hit(self, x, y):
        if self.reached_border and not self.hit:  # 確保音符未被擊中過
            note_x = width // 2 + int(self.radius * math.cos(self.angle))
            note_y = height // 2 + int(self.radius * math.sin(self.angle))
            distance = math.sqrt((x - note_x) ** 2 + (y - note_y) ** 2)
            if distance < note_image.get_width() // 2:  # 使用圖片寬度的一半作為檢測範圍
                self.hit = True  # 標記為已擊中
                # 生成粒子效果
                for _ in range(20):
                    self.particles.append(Particle(note_x, note_y))
                return True
        return False


def show_main_menu():
    # 加載首頁背景圖片
    background_image = pygame.image.load("your_background_image.png").convert()  # 替換為你的圖片路徑
    background_image = pygame.transform.scale(background_image, (width, height))  # 調整圖片大小為全螢幕
    screen.blit(background_image, (0, 0))  # 繪製背景圖片
    # 嘗試加載自定義字體
    font_path = "umeplus-gothic.ttf"  # 替換為你的字體文件路徑
    font = pygame.font.Font(font_path, 74)  # 使用系統預設字體
    title_text = font.render("音樂遊戲", True, WHITE)
    easy_text = font.render("1. 簡單", True, WHITE)
    normal_text = font.render("2. 普通", True, WHITE)
    hard_text = font.render("3. 困難", True, WHITE)
    
    screen.blit(title_text, (width // 2 - title_text.get_width() // 2, height // 2 - 250))
    screen.blit(easy_text, (width // 2 - easy_text.get_width() // 2, height // 2 - 100))
    screen.blit(normal_text, (width // 2 - normal_text.get_width() // 2, height // 2))
    screen.blit(hard_text, (width // 2 - hard_text.get_width() // 2, height // 2 + 100))
    
    pygame.display.flip()

def get_difficulty():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    print("簡單模式選擇")
                    return 1.0  # 簡單
                elif event.key == pygame.K_2:
                    print("普通模式選擇")
                    return 1.5  # 普通
                elif event.key == pygame.K_3:
                    print("困難模式選擇")
                    return 2.0  # 困難
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()  # 退出遊戲

def show_failure_screen():
    # 加載失敗背景圖片
    fail_image = pygame.image.load("your_fail_image.png").convert()  # 替換為你的圖片路徑
    fail_image = pygame.transform.scale(fail_image, (width, height))  # 調整圖片大小為全螢幕
    screen.blit(fail_image, (0, 0))  # 繪製背景圖片
    pygame.display.flip()
    time.sleep(3)  # 停留3秒





def show_score_screen():
    # 設置全螢幕圖片作為背景
    win_image = pygame.image.load("your_win_image.png").convert()
    win_image = pygame.transform.scale(win_image, (width, height))
    screen.blit(win_image, (0, 0))  # 繪製圖片到螢幕上
    
    # 嘗試加載自定義字體
    font_path = "umeplus-gothic.ttf"  # 替換為你的字體文件路徑
    font = pygame.font.Font(font_path, 74)
    score_text = font.render(f"最終分數: {score}", True, BLACK)
    
    # 顯示分數文字
    screen.blit(score_text, (width // 2 - score_text.get_width() // 2, height // 2 - score_text.get_height() // 2-375))
    
    pygame.display.flip()
    time.sleep(3)  # 停留3秒

def reset_game():
    global score, health, notes, difficulty_factor, cap
    pygame.mixer.music.stop()  # 停止音樂
    cap.release()  # 釋放影片資源
    if health==0:
        show_failure_screen()
    else:
        show_score_screen()  # 顯示結算畫面
    show_main_menu()  # 回到主菜單
    difficulty_factor = get_difficulty()  # 獲取新的難度
    pygame.display.flip()  # 更新顯示
    score = 0
    health = 11
    notes.clear()  # 清除音符列表
    # 重新載入影片
    video_path = "your_video_file.mp4"  # 替換為你的影片檔案路徑
    cap = cv2.VideoCapture(video_path)
    pygame.mixer.music.load("your_music_file.mp3")  # 更換為你的音樂檔案
    pygame.mixer.music.play()

# 顯示首頁
show_main_menu()
difficulty_factor = get_difficulty()

# 關閉首頁畫面
screen.fill(WHITE)
pygame.display.flip()

# 載入影片
video_path = "your_video_file.mp4"  # 替換為你的影片檔案路徑
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
pygame.mixer.music.load("your_music_file.mp3")  # 更換為你的音樂檔案
pygame.mixer.music.play()

# 載入 GIF 圖片
center_circle_image = load_gif("center_circle.gif")  # 替換為你的中心圓圈圖片路徑
note_image = load_gif("note.gif")  # 替換為你的音符圖片路徑
outer_circle_image = load_gif("outer_circle.gif")  # 替換為你的外圓圈圖片路徑

# 分數與血量
score = 0
health = 10
font = pygame.font.SysFont(None, 36)

# 獲取音樂長度
music_length = pygame.mixer.Sound("your_music_file.mp3").get_length()

# 遊戲主循環
running = True
clock = pygame.time.Clock()
notes = []
spawn_time = 0

while running:
    dt = clock.tick(60) / 1000  # 設置帧率和時間步長
    music_elapsed = pygame.mixer.music.get_pos() / 1000  # 已播放的音樂時間
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:  # 按下 ESC 鍵退出
                running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            for note in notes:
                if note.check_hit(mouse_x, mouse_y):
                    score += 100  # 命中得分
                    note.hit = True

    # 生成音符 (停止生成音符的時間設為音樂結束前5秒)
    if music_length - music_elapsed > 5:
        spawn_time += dt
        if spawn_time > (1 / difficulty_factor):  # 根據難度調整音符生成速度
            spawn_time = 0
            angle = random.uniform(0, 2 * math.pi)
            notes.append(Note(angle))

    # 更新音符
    for note in notes:
        note.update(dt)

    # 清理已命中的音符
    notes = [note for note in notes if not note.hit or note.particles]
    
    # 顯示失敗畫面
    if health <= 0:
        reset_game()  # 重新設置遊戲
        continue  # 跳過下面的渲染部分

    # 讀取影片幀
    ret, frame = cap.read()
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        ret, frame = cap.read()
    frame = cv2.resize(frame, (width, height))
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame_surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))  # 將影片幀轉換為 pygame surface
    screen.blit(frame_surface, (0, 0))  # 繪製影片幀
    # 圓形中心
    screen.blit(center_circle_image, (width // 2 - center_circle_image.get_width() // 2, height // 2 - center_circle_image.get_height() // 2))
    # 外邊邊框
    screen.blit(outer_circle_image, (width // 2 - outer_circle_image.get_width() // 2, height // 2 - outer_circle_image.get_height() // 2))
    for note in notes:
        note.draw(screen)

    # 繪製分數和血量
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (80, 130))
    health_text = font.render(f"Health: {health}", True, RED)
    screen.blit(health_text, (80, 180))

    pygame.display.flip()

    # 檢查音樂是否播放完畢
    if music_elapsed >= music_length:
        reset_game()  # 音樂播放完畢後顯示結算畫面並重置遊戲

cap.release()
pygame.quit()