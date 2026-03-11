import matplotlib.pyplot as plt
import numpy as np

def plot_rewards(rewards_history, smoothing_window=10):
    rewards_history = np.array(rewards_history)

    if len(rewards_history) >= smoothing_window:
        smoothed = np.convolve(rewards_history, np.ones(smoothing_window)/smoothing_window, mode='valid')
    else:
        smoothed = rewards_history

    plt.figure(figsize=(10,5))
    plt.plot(rewards_history, label="Reward")
    plt.plot(range(smoothing_window-1, len(rewards_history)), smoothed, label="Smoothed Reward", color="red")
    plt.xlabel("Episode")
    plt.ylabel("Reward")
    plt.title("DQN Training Rewards")
    plt.legend()
    plt.show()