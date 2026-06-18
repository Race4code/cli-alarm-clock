import curses
from datetime import datetime

from anyio import key

# from ui.screens.home_screen import HomeScreen

from .base_screen import BaseScreen
# from .home_screen import HomeScreen


class AddAlarmScreen(BaseScreen):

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

        self.input_text = ""
        self.error_message = ""

    def render(self):

        self.stdscr.clear()
        self.stdscr.border()

        self.stdscr.addstr(
            2,
            2,
            "ADD ALARM"
        )

        self.stdscr.addstr(
            4,
            2,
            "Format: HH:MM (24 Hour)"
        )

        self.stdscr.addstr(
            6,
            2,
            self.input_text
        )
        if self.error_message:

            self.stdscr.addstr(
                11,
                2,
                self.error_message,
                curses.A_BOLD
            )

        self.stdscr.refresh()

    def validate_time(self, value):

        try:

            parts = value.split(":")

            if len(parts) != 2:
                return False

            hour = int(parts[0])
            minute = int(parts[1])

            if hour < 0 or hour > 23:
                return False

            if minute < 0 or minute > 59:
                return False

            return True

        except:
            return False
        

    def handle_key(self, key):

        if key == "ESC":
        
            self.screen_manager.show(
                "home"
            )
    
            return
    
        if key == "BACKSPACE":
        
            self.input_text = self.input_text[:-1]
    
            self.error_message = ""
    
            return
    
        if key == "ENTER":
        
            if not self.validate_time(
                self.input_text
            ):
    
                self.error_message = (
                    "Invalid time. Use HH:MM"
                )
    
                return
    
            self.services[
                "alarm_service"
            ].add_alarm(
                self.input_text
            )
    
            self.input_text = ""
    
            self.error_message = ""
    
            self.screen_manager.show(
                "home"
            )
    
            return
    
        if len(key) != 1:
            return
    
        if key not in "0123456789:":
            self.error_message = (
                "Only digits and ':' allowed"
            )
            return
    
        self.error_message = ""
    
        if len(self.input_text) >= 5:
            return
    
        if len(self.input_text) == 2:
        
            if key != ":":
                self.input_text += ":"
    
        self.input_text += key