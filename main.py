from training.trainer import train_agent
from utils.plot import plot_rewards

if __name__ == "__main__":
    rewards, agent = train_agent()
    plot_rewards(rewards)

    # Optional: test trained agent
    env = agent.env = agent.env if hasattr(agent, "env") else None
    if env is None:
        from env.environment import create_env
        env = create_env()
    state, _ = env.reset()
    done = False
    total_reward = 0
    while not done:
        action = agent.choose_action(state)
        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        state = next_state
        total_reward += reward
    print(f"Test Episode Reward: {total_reward}")