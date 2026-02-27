import numpy as np

# Basis states
ket0 = np.array([[1], [0]], dtype=complex)
ket1 = np.array([[0], [1]], dtype=complex)

def normalize(state):
    norm = np.sqrt(np.vdot(state, state))
    return state / norm

def inner_product(state1, state2):
    return np.vdot(state1, state2)

def tensor_product(state1, state2):
    return np.kron(state1, state2)