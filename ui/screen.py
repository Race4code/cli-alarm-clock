import curses


class Screen:

    def __init__(self, stdscr):

        self.stdscr = stdscr

        self.current_time = None
        self.timezone = None
        self.active_alarm = None

    def update_time(self, now):
        self.current_time = now

    def update_timezone(self, tz):
        self.timezone = tz

    def set_alarm(self, alarm):
        self.active_alarm = alarm

    def clear_alarm(self):
        self.active_alarm = None

    def render(self):

        self.stdscr.clear()

        h, w = self.stdscr.getmaxyx()

        self.stdscr.border()

        self.stdscr.addstr(
            1,
            2,
            "CLI CLOCK"
        )

        if self.current_time:

            self.stdscr.addstr(
                3,
                2,
                f"Timezone : {self.timezone}"
            )

            self.stdscr.addstr(
                5,
                2,
                f"Date : {self.current_time.strftime('%d-%b-%Y')}"
            )

            self.stdscr.addstr(
                6,
                2,
                f"Time : {self.current_time.strftime('%I:%M:%S %p')}"
            )

        self.stdscr.addstr(
            10,
            2,
            "[M] Menu"
        )

        self.stdscr.addstr(
            11,
            2,
            "[A] Add Alarm"
        )

        self.stdscr.addstr(
            12,
            2,
            "[V] View Alarms"
        )

        self.stdscr.addstr(
            13,
            2,
            "[T] Change TZ"
        )

        self.stdscr.addstr(
            14,
            2,
            "[Q] Quit"
        )

        self.stdscr.refresh()