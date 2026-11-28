import csv
import matplotlib.pyplot as plt

target_x, target_y = [], []
actual_x, actual_y = [], []

with open("smooth_circle_data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        target_x.append(float(row["target_x"]))
        target_y.append(float(row["target_y"]))
        actual_x.append(float(row["actual_x"]))
        actual_y.append(float(row["actual_y"]))

plt.plot(target_x, target_y, label="Target path")
plt.plot(actual_x, actual_y, label="Actual path")
plt.xlabel("X position (m)")
plt.ylabel("Y position (m)")
plt.title("KUKA End-Effector: Target vs Actual Circle")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()