import csv
import matplotlib.pyplot as plt

times = []
joint_angles = [[] for _ in range(7)]

with open("joint_log.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        times.append(float(row["time_s"]))

        for joint in range(7):
            joint_angles[joint].append(
                float(row[f"joint_{joint}_rad"])
            )

for joint in range(7):
    plt.plot(times, joint_angles[joint], label=f"Joint {joint}")

plt.xlabel("Time (seconds)")
plt.ylabel("Joint angle (radians)")
plt.title("KUKA iiwa joint angles over time")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()