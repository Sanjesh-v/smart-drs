class PitchModel:

    def __init__(self):

        self.stump_x = None

        self.stump_top = None

        self.stump_bottom = None

    def set_stumps(
        self,
        x,
        top,
        bottom
    ):

        self.stump_x = x

        self.stump_top = top

        self.stump_bottom = bottom

    def get_stumps(self):

        return {

            "x": self.stump_x,

            "top": self.stump_top,

            "bottom": self.stump_bottom
        }