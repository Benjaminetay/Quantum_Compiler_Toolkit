from qiskit import transpile

def transpile_circuit(circuit, backend=None):
    return transpile(circuit, backend=backend)
