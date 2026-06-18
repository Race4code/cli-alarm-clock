from zoneinfo import available_timezones

from .base_screen import BaseScreen


class TimezoneScreen(BaseScreen):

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

        self.query = ""

    def render(self):

        self.stdscr.clear()
        self.stdscr.border()

        self.stdscr.addstr(
            1,
            2,
            "TIMEZONE"
        )

        self.stdscr.addstr(
            3,
            2,
            self.query
        )

        matches = [
            tz
            for tz in available_timezones()
            if self.query.lower() in tz.lower()
        ][:10]

        for idx, tz in enumerate(matches):

            self.stdscr.addstr(
                idx + 5,
                2,
                tz
            )

        self.stdscr.refresh()

    def handle_key(self, key):

        # if key == chr(27):
        if key == "ESC":

            self.screen_manager.show("home")

        # elif key == "\n":
        elif key == "ENTER":

            matches = [
                tz
                for tz in available_timezones()
                if self.query.lower() in tz.lower()
            ]

            if matches:

                self.services[
                    "timezone_service"
                ].set_timezone(
                    matches[0]
                )

        elif len(key) == 1:
            self.query += key