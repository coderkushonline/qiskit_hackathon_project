import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/data.csv")

plt.style.use("dark_background")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Fidelity
ax1.plot(
    data["p"], data["fidelity"],
    color="#00f5d4",
    marker="o",
    linewidth=2,
    label="State Fidelity"
)

ax1.set_title("Depolarizing Noise vs Fidelity")
ax1.set_xlabel("Depolarizing Probability (p)")
ax1.set_ylabel("State Fidelity")
ax1.set_ylim(0, 1.05)
ax1.grid(alpha=0.25)
ax1.legend()

# Concurrence
ax2.plot(
    data["p"], data["concurrence"],
    color="#ff6b6b",
    marker="s",
    linewidth=2,
    label="Concurrence"
)

ax2.set_title("Depolarizing Noise vs Entanglement")
ax2.set_xlabel("Depolarizing Probability (p)")
ax2.set_ylabel("Concurrence")
ax2.set_ylim(0, 1.05)
ax2.grid(alpha=0.25)
ax2.legend()

plt.tight_layout()
plt.savefig("QubitGuard_Results.png", dpi=300, bbox_inches="tight")
plt.show()
