# Quantum Compiler Toolkit

A comprehensive quantum compiler toolkit for transpiling, optimizing, and simulating quantum circuits. Built using Python and Qiskit.

## Features

- Quantum circuit parsing from QASM files
- Gate optimization and fusion
- Backend-aware transpilation
- Simulated execution and result visualization
- Extendable plugin system for new quantum devices

## Structure

- `compiler/` – core compilation logic and optimization passes
- `simulator/` – circuit execution using Qiskit's simulator
- `cli/` – command-line interface
- `examples/` – example quantum programs
- `tests/` – unit tests

## Usage

```bash
python cli/main.py compile examples/teleport.qasm
```

---

> ⚛️ Designed for researchers, developers, and quantum enthusiasts.
