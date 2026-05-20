import numpy as np

class Agent:
    def get_action(self, state):
        return np.random.randint(0, 5, len(state))