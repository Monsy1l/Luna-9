import krpc
import time
import csv

conn = krpc.connect()
vessel = conn.space_center.active_vessel
reference_frame = vessel.orbit.body.reference_frame
flight_info = vessel.flight(reference_frame)
engines = vessel.parts.engines
engine = engines[0]
thruster = engine.thrusters[0]


while vessel.thrust <= 0:
    time.sleep(0.05)
zapusk_time = conn.space_center.ut

with open("telemetry_ksp.csv", "w", newline="") as csvfile, open("telemetry_control.csv", "w", newline="") as control:
    kspwriter = csv.writer(csvfile)
    cwriter = csv.writer(control)

    kspwriter.writerow(["time_s", "height_m", "v_vertical_m_s", "v_horizontal_m_s", "mass_kg"])
    cwriter.writerow(["time_s", "thrust_up_N", "thrust_east_N"])

    while True:
        play_time = conn.space_center.ut - zapusk_time  # время
        bedrock_visota = flight_info.bedrock_altitude  # высота от грунта
        v_speed = flight_info.vertical_speed  # вертикальная скорость
        h_speed = flight_info.horizontal_speed  # горизонтальная скорость
        mass_vessel = vessel.mass  # масса ракетки
        thrust = vessel.thrust  # тяга ракеты
        speed = flight_info.speed  # скорость от земли ну или муны

        direction = thruster.thrust_direction(vessel.surface_reference_frame) # относительно земли смотрим
        thrust_up = engine.thrust * direction[0] #
        thrust_east = engine.thrust * direction[2]

        print(f"время {play_time} высота от грунта {bedrock_visota} вертикальная скорость {v_speed} горизонтальная скорость {h_speed} масса ракетки {mass_vessel} тяга ракеты {thrust} скорость от земли ну или муны {speed}")
        kspwriter.writerow([play_time, bedrock_visota, v_speed, h_speed, mass_vessel])
        cwriter.writerow([play_time, thrust_up, thrust_east])
        csvfile.flush()
        control.flush()

        if vessel.situation == conn.space_center.VesselSituation.landed:
            break
        time.sleep(0.1)
