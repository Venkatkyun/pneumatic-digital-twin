# Simulated position and pressure sensors


class PositionSensor:

    def __init__(self, cylinder):

        self.cylinder = cylinder

    def read(self):

        return {
            "position_mm": self.cylinder.position_mm,
            "is_extended": self.cylinder.is_extended,
            "is_retracted": self.cylinder.is_retracted
        }
