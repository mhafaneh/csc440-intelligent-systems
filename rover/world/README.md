# Webots R2025a world

Open [worlds/csc440_rover.wbt](worlds/csc440_rover.wbt) with Webots R2025a. The world uses a small two-wheel course robot built from Webots primitives, a flat floor, and one movable obstacle. No additional assets are needed.

The project directory contains Webots' expected `worlds/` and `controllers/` folders. The small launcher delegates to [the editable rover controller](../controller/rover.py). Starting the world directly reports the rover's starting pose and keeps the motors stopped. Use the [harness](../harness) for seeded movement and rejection checks.
