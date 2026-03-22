from point import Point
import random


class SnakeGame:
    def __init__(self, rows, cols, initial_snake, initial_direction):
        self.rows = rows
        self.cols = cols
        self.score = 0
        self.snake = list(initial_snake)
        self.snake_set = set(self.snake)
        self.direction = initial_direction

        self.directions = {
            0: (-1, 0),
            1: (0, 1),
            2: (1, 0),
            3: (0, -1)
        }

        self.apple = self.generate_apple()

    def generate_apple(self):
        while True:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            point = Point(r, c)
            if point not in self.snake_set:
                return point

    def input(self, command):
        if command < 0 or command > 3:
            return

        if abs(command - self.direction) == 2:
            return

        self.direction = command

    def tick(self):
        current_head = self.snake[-1]
        dr, dc = self.directions[self.direction]
        new_head = Point(current_head.row + dr, current_head.col + dc)

        if (
            new_head.row < 0
            or new_head.row >= self.rows
            or new_head.col < 0
            or new_head.col >= self.cols
        ):
            return False

        tail = self.snake[0]
        growing = new_head == self.apple

        if new_head in self.snake_set and not (new_head == tail and not growing):
            return False

        self.snake.append(new_head)
        self.snake_set.add(new_head)

        if growing:
            self.score += 1
            self.apple = self.generate_apple()
        else:
            tail = self.snake.pop(0)
            self.snake_set.remove(tail)

        return True