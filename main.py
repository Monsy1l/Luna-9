import krpc

conn = krpc.connect() # конект к крпси
vessel = conn.space_center.active_vessel # получение активной ракеты

flight_info = vessel.flight() 
print(flight_info.mean_altitude)