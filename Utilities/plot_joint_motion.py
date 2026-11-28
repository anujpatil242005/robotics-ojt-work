import csv
import matplotlib.pyplot as plt

times = []
joint_angles = [[] for _ in range(7)]

with open("joint_and_ee_motion.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        times.append(float(row["time_seconds"]))
        for i in range(7):
            joint_angles[i].append(float(row[f"joint_{i}"]))

for i, angles in enumerate(joint_angles):
    plt.plot(times, angles, label=f"Joint {i}")

plt.xlabel("Time (seconds)")
plt.ylabel("Joint angle (radians)")
plt.title("KUKA Joint Angles Over Time")
plt.legend()
plt.grid(True)
plt.show()