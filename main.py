import numpy as np
import random
import matplotlib.pyplot as plt

class NetworkTrafficEnv:
    """
    A simple simulated network environment with 3 routing paths.
    States represent congestion levels: 0 (Low), 1 (Medium), 2 (High)
    Actions represent choosing a path: 0 (Path A), 1 (Path B), 2 (Path C)
    """
    def __init__(self):
        self.num_states = 3
        self.num_actions = 3
        self.state = 0

    def reset(self):
        self.state = random.randint(0, self.num_states - 1)
        return self.state

    def step(self, action):
        if action == self.state:
            reward = -10
            next_state = min(self.num_states - 1, self.state + 1)
        else:
            reward = 10
            next_state = max(0, self.state - 1)

        self.state = next_state
        return next_state, reward


class QLearningAgent:
    def __init__(self, num_states, num_actions, alpha=0.1, gamma=0.9, epsilon=0.2):
        self.q_table = np.zeros((num_states, num_actions))
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def choose_action(self, state):
        if random.uniform(0, 1) < self.epsilon:
            return random.randint(0, self.q_table.shape[1] - 1)
        return np.argmax(self.q_table[state])

    def update(self, state, action, reward, next_state):
        best_next_action = np.argmax(self.q_table[next_state])
        td_target = reward + self.gamma * self.q_table[next_state][best_next_action]
        td_error = td_target - self.q_table[state][action]
        self.q_table[state][action] += self.alpha * td_error


if __name__ == "__main__":
    env = NetworkTrafficEnv()
    agent = QLearningAgent(env.num_states, env.num_actions)

    episodes = 500
    rewards_per_episode = []

    for episode in range(episodes):
        state = env.reset()
        total_reward = 0
        for _ in range(20):
            action = agent.choose_action(state)
            next_state, reward = env.step(action)
            agent.update(state, action, reward, next_state)
            state = next_state
            total_reward += reward
        rewards_per_episode.append(total_reward)

    print("Training Complete! Learned Q-Table:")
    print(agent.q_table)

    # Plot training progress
    plt.figure(figsize=(8, 4))
    plt.plot(rewards_per_episode, color='#2ea44f', linewidth=1.5)
    plt.title("Q-Learning Agent Training Progress")
    plt.xlabel("Episodes")
    plt.ylabel("Total Reward")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig("training_results.png")
    plt.show()

