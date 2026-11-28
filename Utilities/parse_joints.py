
import pybullet as p
import pybullet_data

# Connect to PyBullet
physicsClient = p.connect(p.GUI)

# Load PyBullet resources
p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

# Load KUKA robotic arm
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

# Get total number of joints
num_joints = p.getNumJoints(robot)

print("Total joints:", num_joints)

# Create movable joint list
arm_joints = []

# Inspect each joint
for i in range(num_joints):

    joint_info = p.getJointInfo(robot, i)

    joint_name = joint_info[1].decode("utf-8")
    joint_type = joint_info[2]

    print("\nJoint Index:", i)
    print("Joint Name:", joint_name)
    print("Joint Type:", joint_type)

    # Identify movable joints
    if joint_type != p.JOINT_FIXED:
        arm_joints.append(i)

print("\nMovable arm joints:", arm_joints)

# Close connection
p.disconnect()
