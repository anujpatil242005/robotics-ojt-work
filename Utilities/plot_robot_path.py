import csv
import matplotlib.pyplot as plt

xs, ys, zs = [], [], []

with open("end_effector_path.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        xs.append(float(row["x"]))
        ys.append(float(row["y"]))
        zs.append(float(row["z"]))

if not xs:
    raise ValueError("The CSV has no recorded positions.")

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.plot(xs, ys, zs, label="End-effector path")
ax.scatter(xs[0], ys[0], zs[0], label="Start")
ax.scatter(xs[-1], ys[-1], zs[-1], label="End")

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("PyBullet End-Effector Path")
ax.legend()

plt.show()