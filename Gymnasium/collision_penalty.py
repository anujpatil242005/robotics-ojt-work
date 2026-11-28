
import pybullet as p


def calculate_collision_penalty(robot_id, obstacle_id):

    contacts = p.getContactPoints(
        bodyA=robot_id,
        bodyB=obstacle_id
    )

    if len(contacts) > 0:
        return -50

    return 0


if __name__ == "__main__":

    physics_client = p.connect(p.DIRECT)

    import pybullet_data
    p.setAdditionalSearchPath(pybullet_data.getDataPath())

    robot = p.loadSDF(
        "kuka_iiwa/kuka_with_gripper.sdf"
    )[0]

    ee_position = p.getLinkState(robot, 6)[4]

    shape = p.createCollisionShape(
        p.GEOM_BOX,
        halfExtents=[0.05, 0.05, 0.05]
    )

    obstacle = p.createMultiBody(
        baseMass=0,
        baseCollisionShapeIndex=shape,
        basePosition=ee_position
    )

    p.performCollisionDetection()

    penalty = calculate_collision_penalty(
        robot,
        obstacle
    )

    print("Collision penalty:", penalty)

    p.disconnect()
