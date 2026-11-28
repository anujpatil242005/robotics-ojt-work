import csv
import math

center = [0.5, 0.0, 0.5]
radius = 0.1

errors = []

with open("ee_path.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x = float(row["x_m"])
        y = float(row["y_m"])
        z = float(row["z_m"])

        # Distance from this point to the circle's centerline
        radial_distance = math.sqrt(
            (x - center[0]) ** 2 +
            (y - center[1]) ** 2
        )

        radial_error = abs(radial_distance - radius)
        height_error = abs(z - center[2])

        # Combined 3D distance to the nearest point on the ideal circle
        total_error = math.sqrt(radial_error**2 + height_error**2)
        errors.append(total_error)

if not errors:
    print("No path samples found in ee_path.csv.")
else:
    mean_error = sum(errors) / len(errors)
    max_error = max(errors)

    print(f"Samples: {len(errors)}")
    print(f"Mean path error: {mean_error:.4f} m")
    print(f"Maximum path error: {max_error:.4f} m")