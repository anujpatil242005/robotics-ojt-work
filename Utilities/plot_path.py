import csv
import matplotlib.pyplot as plt

target_x, target_y, target_z = [], [], []
actual_x, actual_y, actual_z = [], [], []

with open("ee_path.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        target_x.append(float(row["target_x"]))
        target_y.append(float(row["target_y"]))
        target_z.append(float(row["target_z"]))

        actual_x.append(float(row["actual_x"]))
        actual_y.append(float(row["actual_y"]))
        actual_z.append(float(row["actual_z"]))

plt.plot(target_x, target_z, label="Target path")
plt.plot(actual_x, actual_z, label="Actual path")
plt.xlabel("X position (m)")
plt.ylabel("Z position (m)")
plt.title("End-effector path in X-Z plane")
plt.legend()
plt.axis("equal")
plt.grid(True)
plt.show()