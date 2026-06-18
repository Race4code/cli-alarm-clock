import curses


class Keyboard:

    def __init__(self, stdscr):

        self.stdscr = stdscr

    def get_key(self):

        try:

            key = self.stdscr.getch()

            if key in (
                curses.KEY_BACKSPACE,
                127,
                8
            ):
                return "BACKSPACE"

            if key == -1:
                return None

            if key == 27:
                return "ESC"

            if key in (10, 13):
                return "ENTER"

            if key == 259:
                return "UP"

            if key == 258:
                return "DOWN"

            if 0 <= key <= 255:
                return chr(key)

            return str(key)

        except Exception:
            return None