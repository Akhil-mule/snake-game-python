from curses import KEY_RIGHT, KEY_LEFT, KEY_UP, KEY_DOWN
from point import Point
from snake import SnakeGame
import curses
import threading
import time


def main(stdscr):
    win = curses.newwin(22, 62, 0, 0)
    win.keypad(1)
    curses.noecho()
    curses.curs_set(0)
    win.border(0)
    win.nodelay(1)

    game = SnakeGame(20, 60, [Point(row=0, col=i) for i in range(3)], 1)
    tick_time = 0.1
    game_over = False
    user_input = None
    lock = threading.Lock()

    class InputThread(threading.Thread):
        def __init__(self, game):
            super().__init__()
            self.game = game

        def run(self):
            nonlocal user_input, game_over

            while user_input != 27 and not game_over:
                if user_input is not None:
                    with lock:
                        if user_input == KEY_UP:
                            self.game.input(0)
                        elif user_input == KEY_RIGHT:
                            self.game.input(1)
                        elif user_input == KEY_DOWN:
                            self.game.input(2)
                        elif user_input == KEY_LEFT:
                            self.game.input(3)
                        user_input = None
                time.sleep(0.01)

    def draw():
        win.clear()
        win.border(0)
        win.addstr(0, 2, f"Score: {game.score}")
        win.addstr(0, 45, " SNAKE ")

        win.addch(game.apple.row + 1, game.apple.col + 1, "*")
        for point in game.snake:
            win.addch(point.row + 1, point.col + 1, "o")

        win.refresh()

    input_thread = InputThread(game)
    input_thread.daemon = True
    input_thread.start()

    draw()

    while not game_over and game.tick():
        draw()
        ch = win.getch()
        if ch != -1:
            with lock:
                user_input = ch
        time.sleep(tick_time)

    game_over = True
    stdscr.clear()
    stdscr.refresh()
    print("\nScore:", game.score)


if __name__ == "__main__":
    curses.wrapper(main)