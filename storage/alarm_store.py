import json
from pathlib import Path

from core.models import Alarm


ALARM_FILE = Path("data/alarms.json")


class AlarmStore:

    @staticmethod
    def load():

        if not ALARM_FILE.exists():
            return []

        with open(ALARM_FILE, "r") as f:
            data = json.load(f)

        return [Alarm.from_dict(item) for item in data]

    @staticmethod
    def save(alarms):

        ALARM_FILE.parent.mkdir(exist_ok=True)

        with open(ALARM_FILE, "w") as f:
            json.dump(
                [alarm.to_dict() for alarm in alarms],
                f,
                indent=4
            )