class ScreenManager:

    def __init__(self):
        self.screens = {}
        self.current_screen = None

    def register(self, name, screen):
        self.screens[name] = screen

    def show(self, name):
        self.current_screen = self.screens[name]

    def render(self):
        if self.current_screen:
            self.current_screen.render()

    def handle_key(self, key):
        if self.current_screen:
            self.current_screen.handle_key(key)