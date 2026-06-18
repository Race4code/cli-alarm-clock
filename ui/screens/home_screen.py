from .base_screen import BaseScreen

class HomeScreen(BaseScreen):

    def __init__(
        self,
        stdscr,
        screen_manager,
        services
    ):
        super().__init__(
            stdscr,
            screen_manager,
            services
        )

        self.current_time = None

    def set_time(self, now):
        self.current_time = now

    def render(self):

        self.stdscr.clear()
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
                f"Date : {self.current_time.strftime('%d-%b-%Y')}"
            )

            self.stdscr.addstr(
                4,
                2,
                f"Time : {self.current_time.strftime('%I:%M:%S %p')}"
            )

        self.stdscr.addstr(
            8,
            2,
            "[M] Menu"
        )

        self.stdscr.addstr(
            9,
            2,
            "[A] Add Alarm"
        )

        self.stdscr.addstr(
            10,
            2,
            "[V] View Alarms"
        )

        self.stdscr.addstr(
            11,
            2,
            "[T] Timezone"
        )

        self.stdscr.refresh()

    def handle_key(self, key):

        if key.lower() == "m":
            self.screen_manager.show("menu")

        elif key.lower() == "a":
            self.screen_manager.show("add_alarm")

        elif key.lower() == "v":
            self.screen_manager.show("alarm_list")

        elif key.lower() == "t":
            self.screen_manager.show("timezone")