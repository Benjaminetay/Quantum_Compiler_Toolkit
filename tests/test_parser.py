from compiler.parser import load_qasm

def test_load_qasm():
    qc = load_qasm("examples/teleport.qasm")
    assert qc is not None
