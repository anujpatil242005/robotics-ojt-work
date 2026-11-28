import csv
import matplotlib.pyplot as plt

target_x, target_y, target_z = [], [], []
actual_x, actual_y, actual_z = [], [], []

with open("smooth_circle_data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        target_x.append(float(row["target_x"]))
        target_y.append(float(row["target_y"]))
        target_z.append(float(row["target_z"]))

        actual_x.append(float(row["actual_x"]))
        actual_y.append(float(row["actual_y"]))
        actual_z.append(float(row["actual_z"]))

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.plot(target_x, target_y, target_z, label="Target path")
ax.plot(actual_x, actual_y, actual_z, label="Actual path")

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("KUKA End-Effector Path: 3D")
ax.legend()

plt.tight_layout()
plt.show()