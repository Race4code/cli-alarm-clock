import curses


class Menu:

    def __init__(self, stdscr):

        self.stdscr = stdscr

    def show(self):

        h, w = self.stdscr.getmaxyx()

        width = 40
        height = 10

        y = (h - height) // 2
        x = (w - width) // 2

        win = curses.newwin(
            height,
            width,
            y,
            x
        )

        win.border()

        win.addstr(
            1,
            2,
            "1 Change Timezone"
        )

        win.addstr(
            2,
            2,
            "2 Add Alarm"
        )

        win.addstr(
            3,
            2,
            "3 View Alarms"
        )

        win.addstr(
            4,
            2,
            "4 Delete Alarm"
        )

        win.addstr(
            6,
            2,
            "ESC Back"
        )

        win.refresh()

        return win