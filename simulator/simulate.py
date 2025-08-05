from qiskit import Aer, execute

def run_simulation(circuit):
    backend = Aer.get_backend('qasm_simulator')
    job = execute(circuit, backend, shots=1024)
    return job.result().get_counts()
