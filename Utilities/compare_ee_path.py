import csv
import math
import matplotlib.pyplot as plt

center_x = 0.5
center_y = 0.0
radius = 0.1

actual_x = []
actual_y = []

with open("ee_path.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        actual_x.append(float(row["x_m"]))
        actual_y.append(float(row["y_m"]))

# Ideal target circle
target_x = []
target_y = []

for step in range(241):
    angle = 2 * math.pi * step / 240
    target_x.append(center_x + radius * math.cos(angle))
    target_y.append(center_y + radius * math.sin(angle))

plt.plot(target_x, target_y, label="Target circle")
plt.plot(actual_x, actual_y, label="Actual end-effector path")
plt.xlabel("X (m)")
plt.ylabel("Y (m)")
plt.title("Target vs Actual End-Effector Path")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()