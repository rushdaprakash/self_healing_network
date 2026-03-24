import random

class RLAgent:
    def __init__(self):
        self.q_table = {}

        self.actions = ["ALLOW", "BLOCK", "REROUTE"]

        self.alpha = 0.1
        self.gamma = 0.9
        self.epsilon = 0.2  # exploration

    def get_state(self, packet_rate):
        # Discretize state
        if packet_rate < 30:
            return "LOW"
        elif packet_rate < 70:
            return "MEDIUM"
        else:
            return "HIGH"

    def choose_action(self, state):
        if random.uniform(0, 1) < self.epsilon:
            return random.choice(self.actions)

        if state not in self.q_table:
            self.q_table[state] = {a: 0 for a in self.actions}

        return max(self.q_table[state], key=self.q_table[state].get)

    def update(self, state, action, reward, next_state):
        if state not in self.q_table:
            self.q_table[state] = {a: 0 for a in self.actions}

        if next_state not in self.q_table:
            self.q_table[next_state] = {a: 0 for a in self.actions}

        q_value = self.q_table[state][action]
        max_future = max(self.q_table[next_state].values())

        new_q = q_value + self.alpha * (reward + self.gamma * max_future - q_value)
        self.q_table[state][action] = new_q