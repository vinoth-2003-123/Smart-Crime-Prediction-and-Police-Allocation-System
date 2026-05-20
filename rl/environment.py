import numpy as np
import gym
from gym import spaces

class CrimeEnv(gym.Env):
    def __init__(self):
        self.zones = 5
        self.action_space = spaces.MultiDiscrete([5]*self.zones)
        self.observation_space = spaces.Box(low=0, high=1, shape=(self.zones,))

    def reset(self):
        return np.random.rand(self.zones)

    def step(self, action):
        state = np.random.rand(self.zones)
        reward = sum(action) - np.sum(state*10)
        return state, reward, False, {}