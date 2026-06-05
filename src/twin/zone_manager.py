class ZoneManager:

    def get_zone(
        self,
        cx,
        width
    ):

        if cx < width / 3:

            return "ENTRY"

        elif cx < 2 * width / 3:

            return "HALL"

        return "RESTRICTED"