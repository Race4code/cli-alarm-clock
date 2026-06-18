# import time

# from core.event_bus import EventBus

# from services.clock_service import ClockService
# from services.alarm_service import AlarmService
# from services.timezone_service import TimezoneService


# def on_tick(data):

#     now = data["time"]

#     print(
#         "\r"
#         + now.strftime(
#             "%d-%b-%Y %I:%M:%S %p"
#         ),
#         end=""
#     )


# def on_alarm(data):

#     alarm = data["alarm"]

#     print(
#         f"\n\nALARM TRIGGERED -> {alarm.time}"
#     )


# def main():

#     event_bus = EventBus()

#     timezone_service = TimezoneService()

#     alarm_service = AlarmService(
#         event_bus
#     )

#     clock_service = ClockService(
#         event_bus,
#         timezone_service
#     )

#     event_bus.subscribe(
#         "clock_tick",
#         on_tick
#     )

#     event_bus.subscribe(
#         "alarm_triggered",
#         on_alarm
#     )

#     alarm_service.add_alarm("01:00")

#     clock_service.start()

#     try:

#         while True:
#             time.sleep(1)

#     except KeyboardInterrupt:
#         clock_service.stop()


# if __name__ == "__main__":
#     main()

# PHASE 2: UI

# import curses
# import time

# from core.event_bus import EventBus

# from services.clock_service import ClockService
# from services.alarm_service import AlarmService
# from services.timezone_service import TimezoneService

# from ui.screen import Screen
# from ui.popup import AlarmPopup
# from ui.keyboard import Keyboard


# def run(stdscr):

#     curses.curs_set(0)

#     bus = EventBus()

#     timezone_service = TimezoneService()

#     alarm_service = AlarmService(bus)

#     clock_service = ClockService(
#         bus,
#         timezone_service
#     )

#     screen = Screen(stdscr)

#     popup = AlarmPopup(stdscr)

#     keyboard = Keyboard(stdscr)

#     alarm_state = {
#         "active": None
#     }

#     def on_tick(data):

#         screen.update_time(
#             data["time"]
#         )

#         screen.update_timezone(
#             timezone_service.get_timezone_name()
#         )

#     def on_alarm(data):

#         alarm_state["active"] = data["alarm"]

#     bus.subscribe(
#         "clock_tick",
#         on_tick
#     )

#     bus.subscribe(
#         "alarm_triggered",
#         on_alarm
#     )

#     clock_service.start()

#     while True:

#         screen.render()

#         if alarm_state["active"]:

#             popup.show(
#                 alarm_state["active"]
#             )

#         key = keyboard.get_key()

#         if key == "q":
#             break

#         if key == "x":

#             if alarm_state["active"]:

#                 alarm_service.stop_alarm(
#                     alarm_state["active"].id
#                 )

#                 alarm_state["active"] = None

#         if key == "s":

#             if alarm_state["active"]:

#                 alarm_service.snooze_alarm(
#                     alarm_state["active"].id
#                 )

#                 alarm_state["active"] = None

#         time.sleep(0.1)

#     clock_service.stop()


# if __name__ == "__main__":

#     curses.wrapper(run)



# PHASE 3: UI with Screens
import curses
import time

from core.event_bus import EventBus

from services.clock_service import ClockService
from services.alarm_service import AlarmService
from services.timezone_service import TimezoneService

from ui.keyboard import Keyboard
from ui.popup import AlarmPopup
from ui.screen_manager import ScreenManager

from ui.screens.home_screen import HomeScreen
from ui.screens.menu_screen import MenuScreen
from ui.screens.add_alarm_screen import AddAlarmScreen
from ui.screens.alarm_list_screen import AlarmListScreen
from ui.screens.timezone_screen import TimezoneScreen


def run(stdscr):

    # ----------------------------
    # Curses Setup
    # ----------------------------

    curses.curs_set(0)

    stdscr.nodelay(True)
    stdscr.keypad(True)

    # ----------------------------
    # Core Services
    # ----------------------------

    event_bus = EventBus()

    timezone_service = TimezoneService()

    alarm_service = AlarmService(
        event_bus
    )

    clock_service = ClockService(
        event_bus,
        timezone_service
    )

    # ----------------------------
    # Shared Services
    # ----------------------------

    services = {
        "alarm_service": alarm_service,
        "timezone_service": timezone_service,
        "event_bus": event_bus
    }

    # ----------------------------
    # Screen Manager
    # ----------------------------

    screen_manager = ScreenManager()

    # ----------------------------
    # Screens
    # ----------------------------

    home_screen = HomeScreen(
        stdscr,
        screen_manager,
        services
    )

    menu_screen = MenuScreen(
        stdscr,
        screen_manager,
        services
    )

    add_alarm_screen = AddAlarmScreen(
        stdscr,
        screen_manager,
        services
    )

    alarm_list_screen = AlarmListScreen(
        stdscr,
        screen_manager,
        services
    )

    timezone_screen = TimezoneScreen(
        stdscr,
        screen_manager,
        services
    )

    # ----------------------------
    # Register Screens
    # ----------------------------

    screen_manager.register(
        "home",
        home_screen
    )

    screen_manager.register(
        "menu",
        menu_screen
    )

    screen_manager.register(
        "add_alarm",
        add_alarm_screen
    )

    screen_manager.register(
        "alarm_list",
        alarm_list_screen
    )

    screen_manager.register(
        "timezone",
        timezone_screen
    )

    screen_manager.show("home")

    # ----------------------------
    # Keyboard
    # ----------------------------

    keyboard = Keyboard(stdscr)

    # ----------------------------
    # Alarm Popup
    # ----------------------------

    popup = AlarmPopup(stdscr)

    popup_alarm = None

    # ----------------------------
    # Event Handlers
    # ----------------------------

    def on_clock_tick(data):

        now = data["time"]
        
        # update home screen time

        home_screen.set_time(now)

    def on_alarm_triggered(data):

        nonlocal popup_alarm

        popup_alarm = data["alarm"]

    event_bus.subscribe(
        "clock_tick",
        on_clock_tick
    )

    event_bus.subscribe(
        "alarm_triggered",
        on_alarm_triggered
    )

    # ----------------------------
    # Start Clock
    # ----------------------------

    clock_service.start()

    # ----------------------------
    # Main Loop
    # ----------------------------

    try:

        while True:

            screen_manager.render()

            if popup_alarm:

                popup.show(
                    popup_alarm
                )

            key = keyboard.get_key()

            if key:

                # --------------------
                # Alarm Popup Active
                # --------------------

                if popup_alarm:

                    if key.lower() == "s":

                        alarm_service.snooze_alarm(
                            popup_alarm.id
                        )

                        popup_alarm = None

                    elif key.lower() == "x":

                        alarm_service.stop_alarm(
                            popup_alarm.id
                        )

                        popup_alarm = None

                # --------------------
                # Normal Screen
                # --------------------

                else:

                    if key.lower() == "q":
                        break

                    screen_manager.handle_key(
                        key
                    )

            time.sleep(0.05)

    finally:

        clock_service.stop()


def main():

    curses.wrapper(run)


if __name__ == "__main__":
    main()