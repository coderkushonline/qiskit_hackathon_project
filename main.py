import csv
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from src.noise_model import get_noise_model

# Creating the quantum circuit
ckt1 = QuantumCircuit(2)  # Initialize ckt object
ckt1.h(0)  # Put the qubits in superposition
ckt1.cx(0, 1)  # Create the entanglement

# not measuring cause we want to measure the quantum state itself before collapsing

ideal_dens_sim = AerSimulator(method='density_matrix')

ckt1.save_density_matrix(label="rho") # Save the full density matrix of the circuit ATP


ideal_ckt = transpile(ckt1, ideal_dens_sim)

result = ideal_dens_sim.run(ideal_ckt).result()

rho_ideal = result.data()['rho']

from qiskit.quantum_info import state_fidelity, concurrence

p_values = [0,0.01,0.05,0.10,0.20,0.30]

final_results = []

for prob in p_values:
  nm = get_noise_model(prob)
  # Creating the quantum circuit: Re-Initializing it
  ckt2 = QuantumCircuit(2)  # Initialize ckt object
  ckt2.h(0)  # Put the qubits in superposition
  ckt2.cx(0, 1)  # Create the entanglement

  # not measuring cause we want to measure the quantum state itself before collapsing

  sim = AerSimulator(
      method='density_matrix',
      noise_model = nm
  )
  ckt2.save_density_matrix(label="den_matrix")
  trans_ckt = transpile(ckt2, sim)
  result = sim.run(trans_ckt).result()
  den_matrix = result.data(0)['den_matrix']

  final_results.append([
      prob, 
      state_fidelity(rho_ideal, den_matrix), 
      concurrence(den_matrix)
      ])

with open("data/data.csv", 'w') as f:
  writer = csv.writer(f)

  writer.writerow(["p", "fidelity", "concurrence"])

  for i in range(len(final_results)):
    writer.writerow(final_results[i])