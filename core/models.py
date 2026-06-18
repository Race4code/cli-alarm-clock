from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional


@dataclass
class Alarm:
    id: int
    time: str  # HH:MM
    enabled: bool = True
    snoozed_until: Optional[str] = None
    last_trigger_date: Optional[str] = None

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)