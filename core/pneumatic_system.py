# Pressure, force and air consumption

class PneumaticSystem:

    def __init__(
        self,
        supply_pressure_mpa: float = 0.5,
        atmospheric_pressure_mpa: float = 0.101325
    ):

        if supply_pressure_mpa < 0:
            raise ValueError("Supply pressure cannot be negative.")

        if atmospheric_pressure_mpa <= 0:
            raise ValueError("Atmospheric pressure must be positive.")

        self.supply_pressure = supply_pressure_mpa
        self.atmospheric_pressure = atmospheric_pressure_mpa

        self.total_air_consumed_liters = 0.0
        self.current_flow_lpm = 0.0

        # Air leakage parameters
        self.leakage_rate = 0.0
        self.leakage_flow_lpm = 0.0

    def set_supply_pressure(self, pressure_mpa: float):

        if pressure_mpa < 0:
            raise ValueError("Pressure cannot be negative.")

        self.supply_pressure = pressure_mpa

    def extension_force(self, bore_mm: float) -> float:

        bore = bore_mm / 1000

        area = 3.141592653589793 * bore**2 / 4

        pressure_pa = self.supply_pressure * 1_000_000

        return pressure_pa * area

    def retraction_force(
        self,
        bore_mm: float,
        rod_mm: float
    ) -> float:

        bore = bore_mm / 1000
        rod = rod_mm / 1000

        if rod >= bore:
            raise ValueError("Rod diameter must be smaller than bore.")

        piston_area = 3.141592653589793 * bore**2 / 4
        rod_area = 3.141592653589793 * rod**2 / 4

        annular_area = piston_area - rod_area

        pressure_pa = self.supply_pressure * 1_000_000

        return pressure_pa * annular_area

    def air_consumption_per_cycle(
        self,
        bore_mm: float,
        rod_mm: float,
        stroke_mm: float
    ) -> float:

        bore = bore_mm / 1000
        rod = rod_mm / 1000
        stroke = stroke_mm / 1000

        if bore <= 0 or rod < 0 or stroke < 0:
            raise ValueError("Invalid cylinder dimensions.")

        if rod >= bore:
            raise ValueError("Rod diameter must be smaller than bore.")

        piston_area = 3.141592653589793 * bore**2 / 4
        rod_area = 3.141592653589793 * rod**2 / 4

        annular_area = piston_area - rod_area

        swept_volume = stroke * (
            piston_area + annular_area
        )

        absolute_pressure = (
            self.supply_pressure + self.atmospheric_pressure
        )

        free_air_volume = (
            swept_volume
            * absolute_pressure
            / self.atmospheric_pressure
        )

        # Convert cubic metres to litres
        return free_air_volume * 1000

    def calculate_flow_rate(self, cylinders: list) -> float:

        total_flow = 0.0

        pressure_ratio = (
            self.supply_pressure
            / max(
                cylinder.nominal_pressure
                for cylinder in cylinders
            )
        ) if cylinders else 0.0

        for cylinder in cylinders:

            if cylinder.direction == "extend":

                speed = (
                    cylinder.extension_speed
                    * max(0.0, min(1.0, pressure_ratio))
                )

                area = 3.141592653589793 * cylinder.bore**2 / 4

            elif cylinder.direction == "retract":

                speed = (
                    cylinder.retraction_speed
                    * max(0.0, min(1.0, pressure_ratio))
                )

                piston_area = (
                    3.141592653589793
                    * cylinder.bore**2 / 4
                )

                rod_area = (
                    3.141592653589793
                    * cylinder.rod**2 / 4
                )

                area = piston_area - rod_area

            else:
                continue

            # Flow at atmospheric reference pressure
            absolute_pressure_ratio = (
                self.supply_pressure + self.atmospheric_pressure
            ) / self.atmospheric_pressure

            flow_m3_per_second = (
                speed * area * absolute_pressure_ratio
            )

            total_flow += flow_m3_per_second * 60_000

        return total_flow

    def apply_air_leakage(self, leakage_rate=0.05):
        if leakage_rate < 0:
            raise ValueError("Leakage rate cannot be negative")

        self.pneumatic_system.leakage_rate = leakage_rate

        self.active_faults["air_leakage"] = {
            "active": True,
            "leakage_rate": leakage_rate
        }


    def clear_air_leakage(self):
        self.pneumatic_system.leakage_rate = 0.0
        self.pneumatic_system.leakage_flow_lpm = 0.0

        self.active_faults["air_leakage"] = {
            "active": False,
            "leakage_rate": 0.0
        }

    def update(self, dt: float, cylinders: list):

        if dt <= 0:
            raise ValueError("Time step must be positive.")

        # Apply pressure loss due to air leakage
        if self.leakage_rate > 0:
            self.supply_pressure = max(
                0.0,
                self.supply_pressure - self.leakage_rate * dt
            )

        # Synchronize supply pressure with each cylinder
        for cylinder in cylinders:
            cylinder.pressure = self.supply_pressure

        # Calculate normal airflow
        self.current_flow_lpm = self.calculate_flow_rate(cylinders)

        # Calculate additional leakage airflow
        self.leakage_flow_lpm = (
            self.leakage_rate * 100
        )

        total_flow = self.current_flow_lpm + self.leakage_flow_lpm

        # Accumulate total air consumption
        self.total_air_consumed_liters += (
            total_flow * dt / 60
        )

    def get_state(self) -> dict:

        return {
            "supply_pressure_mpa": self.supply_pressure,
            "current_flow_lpm": self.current_flow_lpm,
            "total_air_consumed_liters":
                self.total_air_consumed_liters,
            "leakage_flow_lpm": self.leakage_flow_lpm,
            "leakage_rate": self.leakage_rate
        }
