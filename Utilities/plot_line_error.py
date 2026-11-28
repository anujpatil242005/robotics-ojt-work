import csv
import matplotlib.pyplot as plt

times = []
errors_mm = []

with open("line_path_data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        times.append(float(row["time_s"]))
        errors_mm.append(float(row["error_m"]) * 1000)

plt.plot(times, errors_mm)
plt.xlabel("Time (seconds)")
plt.ylabel("Position error (mm)")
plt.title("KUKA Straight-Line Tracking Error")
plt.grid(True)
plt.tight_layout()
plt.show()