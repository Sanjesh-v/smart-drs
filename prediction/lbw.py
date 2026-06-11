class LBWEngine:

    def evaluate(self, future_path):

        min_distance = float("inf")

        for x, y in future_path:

            distance = abs(x - self.stump_x)

            min_distance = min(
                min_distance,
                distance
            )

            if (
                distance < 20
                and self.stump_top <= y <= self.stump_bottom
            ):

                confidence = max(
                    60,
                    100 - distance
                )

                return {
                    "decision":"OUT",
                    "confidence":confidence
                }

        return {
            "decision":"NOT OUT",
            "confidence":70
        }