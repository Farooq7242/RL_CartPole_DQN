from env.environment import create_env
from env.agents.dqn_agent import DQNAgent
from config.parameters import EPISODES, TARGET_UPDATE_FREQ

def train_agent(episodes=EPISODES):
    env = create_env()
    agent = DQNAgent()
    rewards_history = []

    for episode in range(episodes):
        state, _ = env.reset()
        total_reward = 0
        done = False

        while not done:
            action = agent.choose_action(state)
            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated

            agent.store(state, action, reward, next_state, done)
            agent.train()

            state = next_state
            total_reward += reward

        rewards_history.append(total_reward)

        # Update target network
        if episode % TARGET_UPDATE_FREQ == 0:
            agent.update_target_network()

        # Logging
        if episode % 20 == 0:
            print(f"Episode {episode}, Reward: {total_reward}, Epsilon: {agent.epsilon:.2f}")

    # Save trained model
    agent.save_model()

    return rewards_history, agent