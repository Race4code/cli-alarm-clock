class BaseScreen:

    def __init__(
        self,
        stdscr,
        screen_manager,
        services
    ):
        self.stdscr = stdscr
        self.screen_manager = screen_manager
        self.services = services

    def render(self):
        pass

    def handle_key(self, key):
        pass