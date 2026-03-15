import random

class RLAgent:
    def __init__(self):
        self.q_table = {}
        self.alpha = 0.1
        self.epsilon = 0.2

    def get_state(self, issue_type, area, pending):
        return (issue_type, area, pending)

    def choose_action(self, state):
        # Initialize state if not present
        if state not in self.q_table:
            self.q_table[state] = {"Low": 0, "Medium": 0, "High": 0}

        # Exploration
        if random.random() < self.epsilon:
            return random.choice(["Low", "Medium", "High"])

        # Exploitation
        return max(self.q_table[state], key=self.q_table[state].get)

    def update(self, state, action, reward):
        # Ensure state exists before updating
        if state not in self.q_table:
            self.q_table[state] = {"Low": 0, "Medium": 0, "High": 0}

        if action not in self.q_table[state]:
            self.q_table[state][action] = 0

        self.q_table[state][action] += self.alpha * reward
