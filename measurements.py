import numpy as np

def measure(state):
    probabilities = np.abs(state.flatten())**2
    outcome = np.random.choice(len(probabilities), p=probabilities)
    return outcome, probabilities