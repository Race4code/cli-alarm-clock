from .base_screen import BaseScreen
# from .home_screen import HomeScreen


class MenuScreen(BaseScreen):

    def render(self):

        self.stdscr.clear()
        self.stdscr.border()

        self.stdscr.addstr(
            2,
            2,
            "MENU"
        )

        self.stdscr.addstr(
            4,
            2,
            "A - Add Alarm"
        )

        self.stdscr.addstr(
            5,
            2,
            "V - View Alarms"
        )

        self.stdscr.addstr(
            6,
            2,
            "T - Timezone"
        )

        self.stdscr.addstr(
            8,
            2,
            "ESC - Back"
        )

        self.stdscr.refresh()


    def handle_key(self, key):
        if key == "ESC":
            self.screen_manager.show("home")
        elif key.lower() == "a":
            self.screen_manager.show("add_alarm")
        elif key.lower() == "v":
            self.screen_manager.show("alarm_list")
        elif key.lower() == "t":
            self.screen_manager.show("timezone")