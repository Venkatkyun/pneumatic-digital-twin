
from core.pneumatic_system import PneumaticSystem

system = PneumaticSystem()

print("Supply pressure:", system.supply_pressure, "MPa")

print(
    "X extension force:",
    round(system.extension_force(25), 2),
    "N"
)

print(
    "X retraction force:",
    round(system.retraction_force(25, 10), 2),
    "N"
)

print(
    "X air consumption per cycle:",
    round(
        system.air_consumption_per_cycle(25, 10, 200),
        3
    ),
    "litres"
)
