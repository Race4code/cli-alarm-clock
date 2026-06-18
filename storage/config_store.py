import json
from pathlib import Path


CONFIG_FILE = Path("data/config.json")


class ConfigStore:

    @staticmethod
    def load():
        if not CONFIG_FILE.exists():
            return {
                "timezone": "Asia/Kolkata"
            }

        with open(CONFIG_FILE, "r") as f:
            return json.load(f)

    @staticmethod
    def save(config):
        CONFIG_FILE.parent.mkdir(exist_ok=True)

        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=4)