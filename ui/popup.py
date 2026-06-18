import curses


class AlarmPopup:

    def __init__(self, stdscr):

        self.stdscr = stdscr

    def show(self, alarm):

        h, w = self.stdscr.getmaxyx()

        width = 40
        height = 8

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
            "ALARM !!!"
        )

        win.addstr(
            3,
            2,
            f"Time : {alarm.time}"
        )

        win.addstr(
            5,
            2,
            "S Snooze"
        )

        win.addstr(
            6,
            2,
            "X Stop"
        )

        win.refresh()

        return win