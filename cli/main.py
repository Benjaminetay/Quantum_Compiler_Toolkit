import sys
from compiler.parser import load_qasm
from compiler.optimizer import optimize_circuit
from compiler.transpiler import transpile_circuit
from simulator.simulate import run_simulation

def main():
    if len(sys.argv) < 3:
        print("Usage: compile <qasm_file>")
        return
    path = sys.argv[2]
    qc = load_qasm(path)
    qc = optimize_circuit(qc)
    qc = transpile_circuit(qc)
    result = run_simulation(qc)
    print("Result:", result)

if __name__ == "__main__":
    main()
