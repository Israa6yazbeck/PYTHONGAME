import tkinter as tk
import random

# Screen size
WIDTH = 400
HEIGHT = 600

# Sizes
PLAYER_WIDTH = 80
PLAYER_HEIGHT = 20
APPLE_SIZE = 20
APPLE_FALL_SPEED = 5
SPEED = 20

SPAWN_INTERVAL = 1500  # ms
UPDATE_DELAY = 30


class Apple:
    def __init__(self, canvas):
        self.canvas = canvas
        x = random.randint(APPLE_SIZE, WIDTH - APPLE_SIZE)
        self.id = canvas.create_oval(
            x - APPLE_SIZE // 2, -APPLE_SIZE,
            x + APPLE_SIZE // 2, 0,
            fill='#FF2D55'
        )
        self.alive = True

    def fall(self):
        if self.alive:
            self.canvas.move(self.id, 0, APPLE_FALL_SPEED)

    def get_pos(self):
        return self.canvas.coords(self.id)

    def remove(self):
        self.alive = False
        self.canvas.delete(self.id)


class Bonus:
    def __init__(self, canvas):
        self.canvas = canvas
        x = random.randint(APPLE_SIZE, WIDTH - APPLE_SIZE)
        self.id = canvas.create_oval(
            x - APPLE_SIZE // 2, -APPLE_SIZE,
            x + APPLE_SIZE // 2, 0,
            fill='#4FB3FF'
        )
        self.alive = True

    def fall(self):
        if self.alive:
            self.canvas.move(self.id, 0, APPLE_FALL_SPEED)

    def get_pos(self):
        return self.canvas.coords(self.id)

    def remove(self):
        self.alive = False
        self.canvas.delete(self.id)


class Player:
    def __init__(self, canvas):
        self.canvas = canvas
        x = WIDTH // 2
        y = HEIGHT - PLAYER_HEIGHT - 10
        self.id = canvas.create_rectangle(
            x - PLAYER_WIDTH // 2, y - PLAYER_HEIGHT // 2,
            x + PLAYER_WIDTH // 2, y + PLAYER_HEIGHT // 2,
            fill='#4FB3FF'
        )
        self.speed = SPEED

    def move_left(self, event=None):
        x1, _, _, _ = self.canvas.coords(self.id)
        if x1 - self.speed >= 0:
            self.canvas.move(self.id, -self.speed, 0)

    def move_right(self, event=None):
        _, _, x2, _ = self.canvas.coords(self.id)
        if x2 + self.speed <= WIDTH:
            self.canvas.move(self.id, self.speed, 0)

    def get_pos(self):
        return self.canvas.coords(self.id)


class Game:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='#0A0E3F')
        self.canvas.pack()

        self.player = Player(self.canvas)
        self.apples = []
        self.bonuses = []
        self.score = 0
        self.lives = 3
        self.running = True

      


        self.score_text = self.canvas.create_text(10, 10, anchor='nw',
                       text=f"Score: {self.score}  Lives: {self.lives}", font=('Arial', 14),
                       fill='#3333FF')

        root.bind('<Left>', self.player.move_left)
        root.bind('<Right>', self.player.move_right)

        self.root.after(SPAWN_INTERVAL, self.spawn_apple)
        self.update()

    def spawn_apple(self):
        if not self.running:
            return
        apple = Apple(self.canvas)
        self.apples.append(apple)
        self.root.after(SPAWN_INTERVAL, self.spawn_apple)

    def spawn_bonus(self):
        bonus = Bonus(self.canvas)
        self.bonuses.append(bonus)

    def update(self):
        if not self.running:
            return

        # -------------------------
        #       APPLES
        # -------------------------
        for apple in list(self.apples):
            apple.fall()
            ax1, ay1, ax2, ay2 = apple.get_pos()

            # Fell down
            if ay1 > HEIGHT:
                apple.remove()
                self.apples.remove(apple)
                self.lives -= 1
                self.update_score_text()
                if self.lives <= 0:
                    self.game_over()
                continue

            # Collision with player
            px1, py1, px2, py2 = self.player.get_pos()
            if (ax2 >= px1 and ax1 <= px2) and (ay2 >= py1 and ay1 <= py2):
                apple.remove()
                try:
                    self.apples.remove(apple)
                except:
                    pass

                self.score += 1
                self.update_score_text()

                if self.score % 10 == 0:
                    self.spawn_bonus()

        # -------------------------
        #       BONUS
        # -------------------------
        for bonus in list(self.bonuses):
            bonus.fall()
            bx1, by1, bx2, by2 = bonus.get_pos()

            # Fell down
            if by1 > HEIGHT:
                bonus.remove()
                try:
                    self.bonuses.remove(bonus)
                except:
                    pass
                continue

            # Collision with player
            px1, py1, px2, py2 = self.player.get_pos()
            if (bx2 >= px1 and bx1 <= px2) and (by2 >= py1 and by1 <= py2):
                bonus.remove()
                try:
                    self.bonuses.remove(bonus)
                except:
                    pass

                self.lives += 1
                self.update_score_text()

        self.root.after(UPDATE_DELAY, self.update)

    def update_score_text(self):
        self.canvas.itemconfigure(
            self.score_text,
            text=f"Score: {self.score}  Lives: {self.lives}"
        )

    def game_over(self):
        self.running = False
        self.canvas.create_text(
            WIDTH // 2, HEIGHT // 2,
            text="Game Over", font=('Arial', 32), fill='#3333FF'
        )


if __name__ == '__main__':
    root = tk.Tk()
    root.title("Catch the Apples")
    game = Game(root)
    root.mainloop()
