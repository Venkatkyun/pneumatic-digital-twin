
class PneumaticCylinder:

    def __init__(
        self,
        name: str,
        bore_mm: float,
        rod_mm: float,
        stroke_mm: float,
        extension_speed: float,
        retraction_speed: float,
        nominal_pressure: float = 0.5
    ):

        self.name = name

        # Dimensions converted to metres
        self.bore = bore_mm / 1000
        self.rod = rod_mm / 1000
        self.stroke = stroke_mm / 1000

        self.extension_speed = extension_speed
        self.retraction_speed = retraction_speed

        self.nominal_pressure = nominal_pressure
        self.pressure = nominal_pressure

        # Initial state
        self.position = 0.0
        self.direction = "stopped"

    def extend(self):
        self.direction = "extend"

    def retract(self):
        self.direction = "retract"

    def stop(self):
        self.direction = "stopped"

    def update(self, dt: float):

        if dt <= 0:
            raise ValueError("Time step must be positive.")

        # Simplified pressure-dependent speed
        pressure_factor = max(
            0.0,
            min(1.0, self.pressure / self.nominal_pressure)
        )

        if self.direction == "extend":

            self.position += (
                self.extension_speed
                * pressure_factor
                * dt
            )

        elif self.direction == "retract":

            self.position -= (
                self.retraction_speed
                * pressure_factor
                * dt
            )

        # Keep position within physical stroke
        self.position = max(
            0.0,
            min(self.stroke, self.position)
        )

        # Correct floating-point precision near endpoints
        tolerance = 1e-9

        if self.position <= tolerance:
            self.position = 0.0

        elif self.stroke - self.position <= tolerance:
            self.position = self.stroke

    @property
    def is_extended(self) -> bool:
        return self.position >= self.stroke

    @property
    def is_retracted(self) -> bool:
        return self.position <= 0.0

    @property
    def position_mm(self) -> float:
        return self.position * 1000

    @property
    def is_moving(self) -> bool:
        return self.direction != "stopped"

    def get_state(self) -> dict:

        return {
            "name": self.name,
            "position_mm": self.position_mm,
            "stroke_mm": self.stroke * 1000,
            "pressure_mpa": self.pressure,
            "direction": self.direction,
            "is_extended": self.is_extended,
            "is_retracted": self.is_retracted
        }
    