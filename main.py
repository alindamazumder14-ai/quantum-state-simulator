import numpy as np
from quantum_states import ket0, ket1, normalize, tensor_product
from quantum_gates import X, H, CNOT, apply_gate
from measurements import measure

# Create superposition state
state = apply_gate(H, ket0)

print("State after Hadamard:")
print(state)

# Measure
outcome, probs = measure(state)
print("\nMeasurement probabilities:", probs)
print("Measured outcome:", outcome)

# Create entangled Bell state
psi = tensor_product(ket0, ket0)
psi = apply_gate(np.kron(H, np.eye(2)), psi)
psi = apply_gate(CNOT, psi)

print("\nBell State:")
print(psi)

outcome, probs = measure(psi)
print("\nBell state probabilities:", probs)
print("Measured outcome:", outcome)