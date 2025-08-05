from qiskit import QuantumCircuit

def load_qasm(file_path):
    with open(file_path, 'r') as f:
        qasm = f.read()
    return QuantumCircuit.from_qasm_str(qasm)
