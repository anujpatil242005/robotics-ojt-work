
import gymnasium as gym
from gymnasium import spaces

import numpy as np
import pybullet as p
import pybullet_data

from complete_reward import calculate_reward, joint_limits


class KukaReachEnv(gym.Env):

    metadata = {"render_modes": ["human"]}

    def __init__(self, render_mode=None):

        super().__init__()

        self.render_mode = render_mode

        # Seven continuous joint velocity commands
        self.action_space = spaces.Box(
            low=-1.0,
            high=1.0,
            shape=(7,),
            dtype=np.float32
        )

        # Observation:
        # 7 joint angles
        # 3 end-effector coordinates
        # 3 target coordinates
        # 1 distance
        self.observation_space = spaces.Box(
            low=-10.0,
            high=10.0,
            shape=(14,),
            dtype=np.float32
        )

        self.target_position = np.array(
            [0.4, 0.0, 0.5],
            dtype=np.float32
        )

        self.end_effector_index = 6

        self.max_steps = 200
        self.current_step = 0

        self.max_joint_velocity = 1.0
        self.simulation_steps = 20

        self.robot = None
        self.plane = None
        self.obstacle = None
        self.physics_client = None

        self.previous_distance = None

    # ======================================
    # CONNECT TO PYBULLET
    # ======================================

    def _connect(self):

        if self.physics_client is not None:
            return

        if self.render_mode == "human":
            self.physics_client = p.connect(p.GUI)
        else:
            self.physics_client = p.connect(p.DIRECT)

        p.setAdditionalSearchPath(
            pybullet_data.getDataPath()
        )

    # ======================================
    # GET OBSERVATION
    # ======================================

    def _get_observation(self):

        joint_angles = [
            p.getJointState(self.robot, i)[0]
            for i in range(7)
        ]

        link_state = p.getLinkState(
            self.robot,
            self.end_effector_index
        )

        end_effector_position = np.array(
            link_state[4],
            dtype=np.float32
        )

        distance = np.linalg.norm(
            end_effector_position - self.target_position
        )

        observation = np.concatenate([
            np.array(joint_angles, dtype=np.float32),
            end_effector_position,
            self.target_position,
            np.array([distance], dtype=np.float32)
        ]).astype(np.float32)

        return observation, float(distance)

    # ======================================
    # RESET ENVIRONMENT
    # ======================================

    def reset(self, seed=None, options=None):

        super().reset(seed=seed)

        self._connect()

        p.resetSimulation()

        p.setGravity(0, 0, -9.81)
        p.setTimeStep(1.0 / 240.0)

        self.plane = p.loadURDF("plane.urdf")

        self.robot = p.loadSDF(
            "kuka_iiwa/kuka_with_gripper.sdf"
        )[0]

        # Reset seven arm joints
        for i in range(7):

            p.resetJointState(
                self.robot,
                i,
                targetValue=0.0
            )

        # Create stationary obstacle
        obstacle_shape = p.createCollisionShape(
            p.GEOM_BOX,
            halfExtents=[0.05, 0.05, 0.05]
        )

        self.obstacle = p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=obstacle_shape,
            basePosition=[0.45, 0.0, 0.25]
        )

        self.current_step = 0

        observation, distance = self._get_observation()

        self.previous_distance = distance

        info = {
            "distance": distance,
            "success": False,
            "collision": False
        }

        return observation, info

    # ======================================
    # STEP ENVIRONMENT
    # ======================================

    def step(self, action):

        action = np.asarray(
            action,
            dtype=np.float32
        )

        action = np.clip(
            action,
            -1.0,
            1.0
        )

        # Convert normalized actions into velocities
        joint_velocities = (
            action * self.max_joint_velocity
        )

        p.setJointMotorControlArray(
            self.robot,
            jointIndices=list(range(7)),
            controlMode=p.VELOCITY_CONTROL,
            targetVelocities=joint_velocities.tolist(),
            forces=[200] * 7
        )

        # Run physics simulation
        for _ in range(self.simulation_steps):
            p.stepSimulation()

        self.current_step += 1

        # Update collision detection
        p.performCollisionDetection()

        # Get observation and distance
        observation, distance = self._get_observation()

        # Read seven current joint angles
        joint_angles = [
            p.getJointState(self.robot, i)[0]
            for i in range(7)
        ]

        # Check collision with the obstacle
        contacts = p.getContactPoints(
            bodyA=self.robot,
            bodyB=self.obstacle
        )

        collision = len(contacts) > 0

        # Check target success
        success = distance < 0.05

        # Calculate complete reward
        reward = calculate_reward(
            old_distance=self.previous_distance,
            new_distance=distance,
            joint_angles=joint_angles,
            joint_limits=joint_limits,
            success=success,
            collision=collision
        )

        self.previous_distance = distance

        # Episode termination
        terminated = success

        truncated = self.current_step >= self.max_steps

        info = {
            "distance": distance,
            "success": success,
            "collision": collision,
            "steps": self.current_step
        }

        return (
            observation,
            float(reward),
            terminated,
            truncated,
            info
        )

    # ======================================
    # CLOSE ENVIRONMENT
    # ======================================

    def close(self):

        if self.physics_client is not None:

            p.disconnect(self.physics_client)

            self.physics_client = None


# ==========================================
# BASIC ENVIRONMENT TEST
# ==========================================

if __name__ == "__main__":

    env = KukaReachEnv()

    observation, info = env.reset()

    print("\nKUKA GYMNASIUM ENVIRONMENT")
    print("-------------------------")

    print("Observation shape:", observation.shape)
    print("Action shape:", env.action_space.shape)
    print("Initial distance:", round(info["distance"], 3))

    for step in range(5):

        action = env.action_space.sample()

        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        print(f"\nStep: {step + 1}")
        print("Distance:", round(info["distance"], 3))
        print("Reward:", round(reward, 3))
        print("Collision:", info["collision"])

        if terminated or truncated:
            break

    env.close()
    print("\nEnvironment closed.")
