from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit_aer import AerSimulator

def get_noise_model(p):
  n_mdl = NoiseModel()
  
  depol_1_error = depolarizing_error(p, 1) # 1 qubit error for h gate
  depol_2_error = depolarizing_error(p, 2)  # 2 qubit error for cx gate

  n_mdl.add_all_qubit_quantum_error(depol_1_error, ["h"]) # adding depolarizing error to h gate
  n_mdl.add_all_qubit_quantum_error(depol_2_error, ["cx"]) # adding 2 qubit depolarizing error to CNOT gate

  return n_mdl