import csv
import matplotlib.pyplot as plt

x_values = []
y_values = []
z_values = []

with open("ee_path.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x_values.append(float(row["x_m"]))
        y_values.append(float(row["y_m"]))
        z_values.append(float(row["z_m"]))

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.plot(x_values, y_values, z_values, label="Actual end-effector path")
ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("Recorded End-Effector Path")
ax.legend()

plt.show()