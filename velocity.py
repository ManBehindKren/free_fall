# Final velocity of a free falling object after given time
gravity = 1.62
time = 2.0
v = round(gravity * time, 2)

print("After", time, "s a free falling object reaches", v, "m/s")

velocity_km = round(v*3.6, 2)
print("Velocity in km/h:", velocity_km, "km/h")

print("under Moon gravity of", gravity, "m/s2")
