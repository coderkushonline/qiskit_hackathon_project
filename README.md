# QubitGuard
Quantum Computers are very sensitive to noise. In real world backend cases, various types of noises are introduced and metrices are calculated. This project (QubitGuard) is an experimental channel which demonstrates how different quantum noise channels affects entanglement, measurement correlations, etc.. This project aims to help users understand the limitations of noisy quantum systems.

### How to run?
1. Create a virtual environment and install all the packages
2. run the main script
3. run the visualization script
4. Results and conclusion will be shown

Example (uv package manager):

```bash 
    uv init
    uv venv
    source .venv/Scripts/activate

    uv add -r requirements.txt

    uv run main.py
    uv run src/visualization.py
```

#### Questions the project aims to answer are:

1. How is quantum information affected by quantum noise?
2. By which noise, entanglement is highly affective?
3. Can a quantum error-correction technique improve reliability?

---
## Steps Involved
Step 1: Importing dependencies and initializing a quantum circuit
Step 2: Implementing the noise model

Step 3: Calculation of quantum metrices
In this step, we will compare and judge our results. We will be calculating three metrices:
1. State fidelity: Measure how closely ideal state and noisy state are related
2. Concurrence: Concurrence measures the entanglement for a two qubit state.


---

### Observation
![visualization_graph](QubitGuard_Results.png)

## Conclusion

With the above experiment, it is clearly demonstrated that increasing depolarizing gate noise reduces both the fidelity and entanglement of a two-qubit Bell state.

Fidelity and Concurrency is seen to be 1 at zero noice, which indicates ideal maximally entangled state.

### Limitations

- Only depolarizing noise was investigated.
- The simulation uses a simple noise model
- No physical quantum hardware was used
- Quantum error correction was not implemented.

### Future Work

- Comparing bit-flip, phase-flip, and depolarizing channels.
-Investigating readout errors.
