from datetime import datetime


class StateManager:

    MAX_TRAJECTORY = 100

    def __init__(self):

        self.entities = {}

    def update(
        self,
        track_id,
        identity,
        zone,
        centroid
    ):

        if (
            track_id
            not in self.entities
        ):

            self.entities[
                track_id
            ] = {

                "identity": identity,
                "zone": zone,
                "trajectory": [],
                "status": "ACTIVE"
            }

        entity = self.entities[
            track_id
        ]

        entity["identity"] = identity
        entity["zone"] = zone

        entity[
            "last_seen"
        ] = datetime.now()

        entity[
            "trajectory"
        ].append(
            centroid
        )

        if len(
            entity[
                "trajectory"
            ]
        ) > self.MAX_TRAJECTORY:

            entity[
                "trajectory"
            ].pop(0)

    def get_entity(
        self,
        track_id
    ):

        return self.entities.get(
            track_id
        )

    def get_all(self):

        return self.entities