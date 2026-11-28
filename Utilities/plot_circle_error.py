import csv
import matplotlib.pyplot as plt

times = []
errors = []

with open("circle_error.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        times.append(float(row["time_s"]))
        errors.append(float(row["error_m"]) * 1000)  # metres to mm

plt.plot(times, errors)
plt.xlabel("Time (seconds)")
plt.ylabel("Position error (mm)")
plt.title("KUKA End-Effector Circle-Tracking Error")
plt.grid(True)
plt.tight_layout()
plt.show()