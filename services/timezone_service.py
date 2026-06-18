from zoneinfo import ZoneInfo

from storage.config_store import ConfigStore


class TimezoneService:

    def __init__(self):
        config = ConfigStore.load()

        self.timezone_name = config.get(
            "timezone",
            "Asia/Kolkata"
        )

    def get_timezone(self):
        return ZoneInfo(self.timezone_name)

    def get_timezone_name(self):
        return self.timezone_name

    def set_timezone(self, tz_name):

        ZoneInfo(tz_name)

        self.timezone_name = tz_name

        ConfigStore.save(
            {
                "timezone": tz_name
            }
        )