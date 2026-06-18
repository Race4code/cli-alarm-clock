from datetime import datetime, timedelta

from core.models import Alarm
from storage.alarm_store import AlarmStore


class AlarmService:

    def __init__(self, event_bus):

        self.event_bus = event_bus

        self.alarms = AlarmStore.load()

        self.event_bus.subscribe(
            "clock_tick",
            self.check_alarms
        )

    def add_alarm(self, hhmm):

        next_id = (
            max(
                [alarm.id for alarm in self.alarms],
                default=0
            ) + 1
        )

        alarm = Alarm(
            id=next_id,
            time=hhmm
        )

        self.alarms.append(alarm)

        AlarmStore.save(self.alarms)

    def get_alarms(self):
        return self.alarms

    def delete_alarm(self, alarm_id):

        self.alarms = [
            a
            for a in self.alarms
            if a.id != alarm_id
        ]

        AlarmStore.save(self.alarms)

    def snooze_alarm(
        self,
        alarm_id,
        current_time
    ):
    
        for alarm in self.alarms:
        
            if alarm.id == alarm_id:
            
                alarm.snoozed_until = (
                    current_time +
                    timedelta(minutes=10)
                ).isoformat()
    
        AlarmStore.save(self.alarms)

    def stop_alarm(self, alarm_id):

        today = datetime.now().date().isoformat()

        for alarm in self.alarms:

            if alarm.id == alarm_id:
                alarm.last_trigger_date = today

        AlarmStore.save(self.alarms)

    def check_alarms(self, data):

        now = data["time"]

        today = now.date().isoformat()

        for alarm in self.alarms:

            if not alarm.enabled:
                continue

            if alarm.snoozed_until:

                snooze_time = datetime.fromisoformat(
                    alarm.snoozed_until
                )

                if now >= snooze_time:

                    alarm.snoozed_until = None

                    self.event_bus.publish(
                        "alarm_triggered",
                        {
                            "alarm": alarm
                        }
                    )

                    AlarmStore.save(self.alarms)

                continue

            if alarm.last_trigger_date == today:
                continue

            current_hhmm = now.strftime("%H:%M")

            if current_hhmm == alarm.time:

                alarm.last_trigger_date = today

                AlarmStore.save(self.alarms)

                self.event_bus.publish(
                    "alarm_triggered",
                    {
                        "alarm": alarm
                    }
                )