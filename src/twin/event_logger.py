import json
from pathlib import Path


class EventLogger:

    def __init__(self):

        self.path = Path(
            "Database/events.json"
        )

        if not self.path.exists():

            self.path.write_text("[]")

    def log(
        self,
        event
    ):

        data = json.loads(
            self.path.read_text()
        )

        data.append(event)

        self.path.write_text(
            json.dumps(
                data,
                indent=4
            )
        )