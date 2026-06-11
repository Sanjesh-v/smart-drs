import numpy as np


class TrajectoryPredictor:

    def predict(
        self,
        points
    ):

        if len(points) < 5:
            return []

        x = np.array(
            [p[0] for p in points]
        )

        y = np.array(
            [p[1] for p in points]
        )

        coeffs = np.polyfit(
            x,
            y,
            2
        )

        future_x = np.linspace(
            x[-1],
            x[-1] + 250,
            50
        )

        future_y = np.polyval(
            coeffs,
            future_x
        )

        return list(
            zip(
                future_x.astype(int),
                future_y.astype(int)
            )
        )