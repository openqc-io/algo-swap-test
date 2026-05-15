"""Auto-generated template for swap-test.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// SWAP test: estimate |<psi|phi>|^2\n// q[0]: ancilla, q[1]: |psi>=|0>, q[2]: |phi>=|+>\nqreg q[3];\ncreg c[1];\n// Prepare |phi> = |+>\nh q[2];\n// SWAP test\nh q[0];\ncswap q[0],q[1],q[2];\nh q[0];\n// P(1) = (1 - |<0|+>|^2) / 2 = (1 - 0.5) / 2 = 0.25\nmeasure q[0] -> c[0];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
