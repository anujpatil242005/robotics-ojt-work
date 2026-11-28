import csv
import math

errors = []

with open("ee_path.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        dx = float(row["target_x"]) - float(row["actual_x"])
        dy = float(row["target_y"]) - float(row["actual_y"])
        dz = float(row["target_z"]) - float(row["actual_z"])

        errors.append(math.sqrt(dx * dx + dy * dy + dz * dz))

if errors:
    average_error = sum(errors) / len(errors)
    max_error = max(errors)

    print(f"Samples: {len(errors)}")
    print(f"Average tracking error: {average_error:.4f} m")
    print(f"Maximum tracking error: {max_error:.4f} m")
else:
    print("No path data found in ee_path.csv")