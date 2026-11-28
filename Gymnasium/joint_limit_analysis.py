
import pybullet as p
import pybullet_data

physics_client = p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

SAFETY_MARGIN = 0.2

print("\nJOINT LIMIT SAFETY ANALYSIS\n")

for i in range(7):
    info = p.getJointInfo(robot, i)

    lower = info[8]
    upper = info[9]

    current_angle = p.getJointState(robot, i)[0]

    distance_to_lower = current_angle - lower
    distance_to_upper = upper - current_angle

    if distance_to_lower < SAFETY_MARGIN:
        status = "NEAR LOWER LIMIT"
    elif distance_to_upper < SAFETY_MARGIN:
        status = "NEAR UPPER LIMIT"
    else:
        status = "SAFE"

    print(f"Joint {i}:")
    print(f"  Current angle: {current_angle:.3f} rad")
    print(f"  Lower limit: {lower:.3f} rad")
    print(f"  Upper limit: {upper:.3f} rad")
    print(f"  Status: {status}\n")

p.disconnect()
