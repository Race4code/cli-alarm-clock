import threading
import time
from datetime import datetime


class ClockService:

    def __init__(
        self,
        event_bus,
        timezone_service
    ):
        self.event_bus = event_bus
        self.timezone_service = timezone_service

        self.running = False

    def start(self):

        self.running = True

        threading.Thread(
            target=self._run,
            daemon=True
        ).start()

    def stop(self):
        self.running = False

    def _run(self):

        while self.running:

            now = datetime.now(
                self.timezone_service.get_timezone()
            )

            # print("CLOCK TICK:", now)

            self.event_bus.publish(
                "clock_tick",
                {
                    "time": now
                }
            )

            time.sleep(1)