from datetime import datetime


class DwellTimeAnalyzer:

    def __init__(self):

        self.entry_times = {}

    def enter_zone(
        self,
        track_id
    ):

        self.entry_times[
            track_id
        ] = datetime.now()

    def get_dwell_time(
        self,
        track_id
    ):

        if (
            track_id
            not in self.entry_times
        ):

            return 0

        delta = (
            datetime.now()
            -
            self.entry_times[
                track_id
            ]
        )

        return delta.total_seconds()