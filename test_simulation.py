
from core.cylinder import PneumaticCylinder

cylinder = PneumaticCylinder(
    name="Axis X",
    bore_mm=25,
    rod_mm=10,
    stroke_mm=200,
    extension_speed=0.25,
    retraction_speed=0.30
)

print("Starting extension...")

cylinder.extend()

for i in range(10):
    cylinder.update(0.1)
    print(cylinder.get_state())

print("\nRetracting...")

cylinder.retract()

for i in range(10):
    cylinder.update(0.1)
    print(cylinder.get_state())
