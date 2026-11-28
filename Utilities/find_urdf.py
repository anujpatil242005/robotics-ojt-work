import pybullet_data
import os

# Get PyBullet data directory
data_path = pybullet_data.getDataPath()

# Construct URDF path
urdf_path = os.path.join(
    data_path,
    "kuka_iiwa",
    "model.urdf"
)

print("PyBullet Data Directory:")
print(data_path)

print("\nKUKA URDF Location:")
print(urdf_path)

# Check whether file exists
if os.path.exists(urdf_path):
    print("\nURDF file found successfully!")
else:
    print("\nURDF file not found!")