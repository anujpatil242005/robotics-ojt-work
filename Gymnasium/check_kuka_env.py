
from gymnasium.utils.env_checker import check_env
from kuka_rl_env import KukaReachEnv

# Create the custom KUKA environment
env = KukaReachEnv()

print("Starting KUKA environment validation...")

try:
    # Check whether the environment follows Gymnasium API
    check_env(env, skip_render_check=True)

    print("\nSUCCESS!")
    print("Your KUKA environment passed validation.")

finally:
    env.close()
    print("Environment closed.")
