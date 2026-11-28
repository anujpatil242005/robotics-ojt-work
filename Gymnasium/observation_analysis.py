
from kuka_rl_env import KukaReachEnv

env = KukaReachEnv()

observation, info = env.reset()

labels = [
    "Joint 1 angle",
    "Joint 2 angle",
    "Joint 3 angle",
    "Joint 4 angle",
    "Joint 5 angle",
    "Joint 6 angle",
    "Joint 7 angle",
    "End effector X",
    "End effector Y",
    "End effector Z",
    "Target X",
    "Target Y",
    "Target Z",
    "Distance to target"
]

print("KUKA OBSERVATION ANALYSIS")
print("-" * 40)

for index, label in enumerate(labels):
    print(f"{label}: {observation[index]:.4f}")

print("-" * 40)
print("Total observations:", len(observation))
print("Initial distance:", info["distance"])

env.close()
