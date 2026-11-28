import csv
import matplotlib.pyplot as plt

CSV_FILE = "robot_motion.csv"

times = []
joint_data = [[] for _ in range(7)]

with open(CSV_FILE, newline="") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        times.append(float(row["time_seconds"]))

        for joint_index in range(7):
            joint_data[joint_index].append(
                float(row[f"joint_{joint_index}_radians"])
            )

for joint_index in range(7):
    plt.plot(
        times,
        joint_data[joint_index],
        label=f"Joint {joint_index + 1}"
    )

plt.title("Recorded KUKA Joint Angles")
plt.xlabel("Time (seconds)")
plt.ylabel("Angle (radians)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()