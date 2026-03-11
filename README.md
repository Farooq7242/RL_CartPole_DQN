# Deep Q-Network (DQN) Reinforcement Learning Project

## 📌 Project Overview

This project implements a **Deep Q-Network (DQN)** agent to solve the **CartPole-v1 environment** using Reinforcement Learning.

The agent learns to balance a pole on a moving cart by interacting with the environment and optimizing its policy using a neural network.

The implementation includes:

* Deep Q-Network (DQN)
* Experience Replay
* Target Network
* Double DQN update
* Reward Visualization
* Model Saving and Loading

---

# 🧠 Reinforcement Learning Concept

Reinforcement Learning (RL) is a type of machine learning where an **agent learns by interacting with an environment**.

Key Components:

* **Agent** → Learner / Decision maker
* **Environment** → Where the agent acts
* **State** → Current situation
* **Action** → Decision taken by agent
* **Reward** → Feedback signal

The goal is to **maximize cumulative reward over time**.

---

# 🎮 Environment

This project uses:

Gymnasium Environment:

```
CartPole-v1
```

Goal:

Balance the pole on the cart by applying left or right force.

State Space:

```
Cart Position
Cart Velocity
Pole Angle
Pole Angular Velocity
```

Action Space:

```
0 → Push cart left
1 → Push cart right
```

---

# 🧱 Project Structure

```
rl_project
│
├── config
│   └── parameters.py
│
├── env
│   ├── environment.py
│   └── agents
│       └── dqn_agent.py
│
├── models
│   └── dqn_model.py
│
├── training
│   └── trainer.py
│
├── utils
│   └── plot.py
│
├── models
│   └── dqn_cartpole.pth
│
├── main.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/rl-dqn-cartpole.git
```

Move to project directory:

```
cd rl-dqn-cartpole
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# ▶️ Run Training

Run the main script:

```
python main.py
```

This will:

1. Train the DQN agent
2. Save the trained model
3. Plot training rewards
4. Run a test episode

---

# 📊 Training Output

During training you will see logs like:

```
Episode 20, Reward: 25, Epsilon: 0.90
Episode 40, Reward: 38, Epsilon: 0.82
Episode 60, Reward: 60, Epsilon: 0.74
```

Reward graph example:

```
Reward vs Episode
```

(Smoothed curve shows learning progress)

---

# 🧠 Model Architecture

Neural Network:

```
Input Layer: 4
Hidden Layer: 128
Hidden Layer: 128
Output Layer: 2
```

Activation Function:

```
ReLU
```

Loss Function:

```
Mean Squared Error
```

Optimizer:

```
Adam
```

---

# 🧪 Hyperparameters

```
Gamma = 0.99
Learning Rate = 0.001
Batch Size = 64
Memory Size = 10000
Episodes = 300
Epsilon Decay = 0.995
```

---

# 📈 Learning Techniques Used

This implementation includes:

✅ Experience Replay
✅ Target Network
✅ Double DQN
✅ Epsilon-Greedy Exploration

These techniques stabilize deep reinforcement learning training.

---

# 💾 Model Saving

After training the model is saved as:

```
models/dqn_cartpole.pth
```

You can load it later for inference or testing.

---

# 🚀 Future Improvements

Possible improvements:

* Prioritized Experience Replay
* Dueling DQN
* PPO / Actor-Critic comparison
* Training visualization dashboard
* TensorBoard logging

---

# 👨‍💻 Author

Farooq Khan

Machine Learning & AI Enthusiast
Focused on Deep Learning, Reinforcement Learning and Data Science.

---

# ⭐ If you like this project

Give the repository a star ⭐
