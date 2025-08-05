from qiskit.transpiler.passes import Optimize1qGates, CommutativeCancellation
from qiskit.transpiler import PassManager

def optimize_circuit(circuit):
    pm = PassManager()
    pm.append([Optimize1qGates(), CommutativeCancellation()])
    return pm.run(circuit)
