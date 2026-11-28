import csv
import math
import matplotlib.pyplot as plt

times = []
positions = []

with open("ee_recording.csv", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        times.append(float(row["time_seconds"]))
        positions.append((
            float(row["x"]),
            float(row["y"]),
            float(row["z"])
        ))

if len(positions) < 2:
    raise ValueError("Need at least two recorded samples.")

speed_times = []
speeds = []

for i in range(1, len(positions)):
    x1, y1, z1 = positions[i - 1]
    x2, y2, z2 = positions[i]

    distance = math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2 +
        (z2 - z1) ** 2
    )

    dt = times[i] - times[i - 1]
    if dt > 0:
        speed_times.append(times[i])
        speeds.append(distance / dt)

if not speeds:
    raise ValueError("No positive time intervals found in the CSV.")

plt.plot(speed_times, speeds)
plt.xlabel("Time (seconds)")
plt.ylabel("Estimated speed (m/s)")
plt.title("End-Effector Speed Over Time")
plt.grid(True)
plt.show()