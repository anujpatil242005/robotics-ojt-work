import csv
import matplotlib.pyplot as plt

x_values = []
y_values = []
z_values = []

with open("ee_recording.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x_values.append(float(row["x"]))
        y_values.append(float(row["y"]))
        z_values.append(float(row["z"]))

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.plot(x_values, y_values, z_values, marker=".", markersize=2)
ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("Recorded End-Effector Path")

plt.show()