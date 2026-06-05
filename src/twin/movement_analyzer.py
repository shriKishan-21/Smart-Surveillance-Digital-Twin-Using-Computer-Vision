class MovementAnalyzer:

    def get_direction(
        self,
        trajectory
    ):

        if len(trajectory) < 2:
            return "STATIONARY"

        x1, y1 = trajectory[-2]
        x2, y2 = trajectory[-1]

        dx = x2 - x1
        dy = y2 - y1

        if abs(dx) > abs(dy):

            if dx > 0:
                return "RIGHT"

            return "LEFT"

        else:

            if dy > 0:
                return "DOWN"

            return "UP"