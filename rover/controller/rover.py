"""Small Webots motion baseline for tracing the course interfaces."""
import json
import math
import os
from pathlib import Path
import random
import sys

from controller import Supervisor

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validator"))
from rover_goal import SIM_ARENA_BOUND, parse_simulator_goal

OUTPUT_PREFIX = "CSC440_RESULT "
ARENA_BOUND = SIM_ARENA_BOUND
ARRIVAL_RADIUS = 0.045
SENSOR_STOP = 180.0


def motor_pair(robot):
    left = robot.getDevice("left wheel motor")
    right = robot.getDevice("right wheel motor")
    for motor in (left, right):
        motor.setPosition(float("inf"))
        motor.setVelocity(0)
    return left, right


def sensor_readings(sensors, trial, rng, step):
    dropout_every = trial.get("dropout_every", 0)
    if dropout_every and (step + 1) % dropout_every == 0:
        return None
    first, second = (sensor.getValue() for sensor in sensors)
    shared_noise = rng.gauss(0, trial.get("noise", 0))
    bias = trial.get("sensor_bias_per_step", 0) * step
    return first + bias + shared_noise, second + shared_noise


def sensor_sample(sensors, trial, rng, step):
    readings = sensor_readings(sensors, trial, rng, step)
    return max(readings) if readings is not None else None


def drive(robot, body, wheels, target, trial, timestep, start):
    sensors = [robot.getDevice(name) for name in ("ps0", "ps7")]
    for sensor in sensors:
        sensor.enable(timestep)
    rng = random.Random(trial["seed"])
    last_position = start
    distance = 0.0
    issued = 0
    missing = 0
    readings = 0
    sensor_total = 0.0
    peak_sensor = 0.0
    contacts = 0
    reason = "time_limit"
    max_steps = round(trial.get("max_sim_seconds", 14) * 1000 / timestep)
    for step in range(max_steps):
        if robot.step(timestep) == -1:
            reason = "simulation_interrupted"
            break
        position = tuple(body.getPosition()[:2])
        distance += math.dist(position, last_position)
        last_position = position
        if any(contact.point[2] > 0.006 for contact in body.getContactPoints(True)):
            contacts += 1
            reason = "obstacle_contact"
            break
        if max(abs(value) for value in position) > ARENA_BOUND:
            reason = "arena_boundary"
            break
        if math.dist(position, target) <= ARRIVAL_RADIUS:
            reason = "reached"
            break
        observed = sensor_sample(sensors, trial, rng, step)
        if observed is None or not math.isfinite(observed):
            missing += 1
            for wheel in wheels:
                wheel.setVelocity(0)
            continue
        readings += 1
        sensor_total += observed
        peak_sensor = max(peak_sensor, observed)
        if observed > SENSOR_STOP:
            reason = "obstacle_stop"
            break
        dx, dy = (target[axis] - position[axis] for axis in range(2))
        orientation = body.getOrientation()
        heading = math.atan2(orientation[3], orientation[0])
        error = (math.atan2(dy, dx) - heading + math.pi) % (2 * math.pi) - math.pi
        turn = max(-2.0, min(2.0, 3.0 * error))
        forward = 4.5 if abs(error) < 0.30 else 0
        wheels[0].setVelocity(forward - turn)
        wheels[1].setVelocity(forward + turn)
        if forward or turn:
            issued += 1
    for wheel in wheels:
        wheel.setVelocity(0)
    return {
        "status": reason,
        "position": last_position,
        "path_m": distance,
        "motion_commands": issued,
        "missing_samples": missing,
        "sensor_samples": readings,
        "sensor_mean": sensor_total / readings if readings else None,
        "sensor_peak": peak_sensor if readings else None,
        "obstacle_contacts": contacts,
    }


def main():
    robot = Supervisor()
    body = robot.getSelf()
    config = os.environ.get("CSC440_SIM_CASE")
    trial = json.loads(config) if config else {"seed": 440, "raw": '{"action":"report"}'}
    obstacle = trial.get("obstacle")
    if obstacle is not None:
        robot.getFromDef("COURSE_OBSTACLE").getField("translation").setSFVec3f([*obstacle, 0.055])
    if trial.get("narrow_passage"):
        for side, y in (("NORTH", 0.095), ("SOUTH", -0.095)):
            rail = robot.getFromDef(f"COURSE_RAIL_{side}")
            rail.getField("translation").setSFVec3f([0.33, y, 0.055])
    wheels = motor_pair(robot)
    pose = body.getPosition()
    start = tuple(pose[:2])
    began = robot.getTime()
    _, reason, proposal = parse_simulator_goal(trial["raw"])
    goal_dispatched = proposal is not None and proposal["action"] == "goto"
    if goal_dispatched:
        target = (proposal["x"], proposal["y"])
        result = drive(robot, body, wheels, target, trial, int(robot.getBasicTimeStep()), start)
        result["initial_target"] = target
        result.setdefault("target", target)
    else:
        result = {
            "status": proposal["action"] if proposal else "rejected",
            "position": start,
            "path_m": 0,
            "motion_commands": 0,
            "obstacle_contacts": 0,
        }
    result.update(seed=trial["seed"], validator_reason=reason, goal_dispatched=goal_dispatched,
                  sim_seconds=robot.getTime() - began)
    serialized = json.dumps(result, allow_nan=False)
    evidence = os.environ.get("CSC440_RESULT_PATH")
    if evidence:
        Path(evidence).write_text(serialized + "\n", encoding="utf-8")
    print(OUTPUT_PREFIX + serialized, flush=True)
    if config:
        robot.simulationQuit(0)


if __name__ == "__main__":
    main()
