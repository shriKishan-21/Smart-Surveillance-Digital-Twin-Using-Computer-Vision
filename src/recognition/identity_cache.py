class IdentityCache:

    def __init__(self):

        self.cache = {}

    def exists(self, track_id):

        return track_id in self.cache

    def get(self, track_id):

        return self.cache.get(
            track_id,
            "Unknown"
        )

    def set(
        self,
        track_id,
        identity
    ):

        self.cache[
            track_id
        ] = identity

    def remove(
        self,
        track_id
    ):

        if track_id in self.cache:

            del self.cache[
                track_id
            ]