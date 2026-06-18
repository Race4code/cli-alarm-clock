from .base_screen import BaseScreen


class AlarmListScreen(BaseScreen):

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

        self.selected = 0

    def render(self):

        self.stdscr.clear()
        self.stdscr.border()

        alarms = self.services[
            "alarm_service"
        ].get_alarms()

        self.stdscr.addstr(
            1,
            2,
            "ALARMS"
        )

        for idx, alarm in enumerate(alarms):

            prefix = "> " if idx == self.selected else "  "

            self.stdscr.addstr(
                idx + 3,
                2,
                f"{prefix}{alarm.id} {alarm.time}"
            )

        self.stdscr.refresh()

    def handle_key(self, key):

        alarms = self.services[
            "alarm_service"
        ].get_alarms()

        if key == "d":

            if alarms:

                self.services[
                    "alarm_service"
                ].delete_alarm(
                    alarms[self.selected].id
                )

        # elif key == chr(27):
        elif key == "ESC":

            self.screen_manager.show("home")

        elif key == "j":

            self.selected = min(
                self.selected + 1,
                len(alarms) - 1
            )

        elif key == "k":

            self.selected = max(
                self.selected - 1,
                0
            )