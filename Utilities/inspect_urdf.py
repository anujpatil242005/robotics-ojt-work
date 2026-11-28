
import pybullet_data
import os
import xml.etree.ElementTree as ET

# 1. Locate KUKA URDF
data_path = pybullet_data.getDataPath()

urdf_path = os.path.join(
    data_path,
    "kuka_iiwa",
    "model.urdf"
)

# 2. Read the URDF XML file
tree = ET.parse(urdf_path)

root = tree.getroot()

print("Robot Name:", root.attrib["name"])

# 3. Extract all links
links = root.findall("link")

print("\nTotal Links:", len(links))

for link in links:
    print("Link:", link.attrib["name"])

# 4. Extract all joints
joints = root.findall("joint")

print("\nTotal Joints:", len(joints))

for joint in joints:

    print("\nJoint Name:", joint.attrib["name"])

    print("Joint Type:", joint.attrib["type"])

    parent = joint.find("parent")
    child = joint.find("child")

    print("Parent:", parent.attrib["link"])
    print("Child:", child.attrib["link"])

print("\nURDF inspection completed!")
