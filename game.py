import pygame
import random
import sys

class Game:
    def __init__(self):
        pygame.init()
        # 窗口
        self.WIDTH, self.HEIGHT = 500, 600
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("躲避陨石")

        # 颜色
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.RED   = (255, 0, 0)

        # 字体
        self.font = pygame.font.SysFont("Arial", 28)
        self.big_font = pygame.font.SysFont("Arial", 48)

        # 玩家
        self.player_size = 50
        self.player_speed = 7
        self.player_x = self.WIDTH // 2 - self.player_size // 2
        self.player_y = self.HEIGHT - self.player_size - 10

        # 敌人
        self.enemy_size = 50
        self.enemies = []
        self.enemy_speed = 5

        # 分数
        self.score = 0

        # 时钟
        self.clock = pygame.time.Clock()

    def draw_text(self, text, font, color, x, y):
        """绘制文本"""
        text_obj = font.render(text, True, color)
        rect = text_obj.get_rect(center=(x, y))
        self.screen.blit(text_obj, rect)

    def reset(self):
        """重置游戏"""
        self.player_x = self.WIDTH // 2 - self.player_size // 2
        self.player_y = self.HEIGHT - self.player_size - 10
        self.enemies = []
        self.enemy_speed = 5
        self.score = 0

    def drop_enemies(self):
        """生成敌人"""
        if len(self.enemies) < 10 and random.random() < 0.05:
            x_pos = random.randint(0, self.WIDTH - self.enemy_size)
            self.enemies.append(pygame.Rect(x_pos, 0, self.enemy_size, self.enemy_size))

    def update_enemies(self):
        """更新敌人位置"""
        for enemy in self.enemies[:]:
            enemy.y += self.enemy_speed
            if enemy.y > self.HEIGHT:
                self.enemies.remove(enemy)
                self.score += 1

    def draw_enemies(self):
        for enemy in self.enemies:
            pygame.draw.rect(self.screen, self.WHITE, enemy)

    def collision_check(self, player_rect):
        """碰撞检测"""
        for enemy in self.enemies:
            if enemy.colliderect(player_rect):
                return True
        return False

    def main_menu(self):
        """主菜单"""
        while True:
            self.screen.fill(self.BLACK)
            self.draw_text("躲避陨石", self.big_font, self.WHITE, self.WIDTH//2, self.HEIGHT//3)
            self.draw_text("ENTER 开始游戏", self.font, self.WHITE, self.WIDTH//2, self.HEIGHT//2)
            self.draw_text("ESC 退出", self.font, self.WHITE, self.WIDTH//2, self.HEIGHT//2 + 60)

            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        self.game_loop()
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

    def game_over(self):
        """游戏结束界面"""
        while True:
            self.screen.fill(self.BLACK)
            self.draw_text(f"游戏结束！得分: {self.score}", self.font, self.RED, self.WIDTH//2, self.HEIGHT//3)
            self.draw_text("ENTER 重新开始", self.font, self.WHITE, self.WIDTH//2, self.HEIGHT//2)
            self.draw_text("ESC 返回菜单", self.font, self.WHITE, self.WIDTH//2, self.HEIGHT//2 + 50)

            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        self.reset()
                        self.game_loop()
                    if event.key == pygame.K_ESCAPE:
                        self.reset()
                        return  # 回到菜单

    def game_loop(self):
        """游戏主循环"""
        running = True
        while running:
            self.screen.fill(self.BLACK)

            # 事件监听
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # 玩家移动
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and self.player_x > 0:
                self.player_x -= self.player_speed
            if keys[pygame.K_RIGHT] and self.player_x < self.WIDTH - self.player_size:
                self.player_x += self.player_speed

            # 敌人更新
            self.drop_enemies()
            self.update_enemies()

            # 绘制
            player_rect = pygame.Rect(self.player_x, self.player_y, self.player_size, self.player_size)
            pygame.draw.rect(self.screen, self.RED, player_rect)
            self.draw_enemies()

            # 碰撞检测
            if self.collision_check(player_rect):
                self.game_over()
                return

            # 显示分数
            score_text = self.font.render(f"分数: {self.score}", True, self.WHITE)
            self.screen.blit(score_text, (10, 10))

            # 难度递增
            self.enemy_speed = 5 + self.score // 10

            pygame.display.update()
            self.clock.tick(30)


if __name__ == "__main__":
    game = Game()
    game.main_menu()
