# qubits = ["q1", "q2", "q3"]
# for qubit in qubits:
#     print("Applying H gate to qubit", qubit)

# Ex.2
# number_of_qubits = 5
# for qubit in range(number_of_qubits):
#     print("Qubit:", qubit)

# Ex.3
# circuit = [1, 3, 5, 7]
# for qubit in range(5):
#     print(circuit.h(qubit))

# # Ex.4
# import random
# for shot in range(10):
#     result = random.choice([0, 1])
#     print(result)

# ### Ex. 5
# import random
# zeros = 0
# ones = 0
# for shot in range(100):
#     result = random.choice([0, 1])
#     if result == 0:
#         zeros += 1
#     else:
#         ones += 1
# print("Zeros:", zeros)
# print("Ones:", ones)

#### Ex. 6
# number_of_qubits = 4
# for qubit in range(number_of_qubits):
#     print("Applying H gate to qubit", qubit)

#### Ex. 7
# number_of_qubits = 6
# for qubit in range(number_of_qubits):
#     if qubit % 2 == 0:
#         print("Applying H gate to gate", qubit)


# ##### Ex. 8
# number_of_qubits = 6

# for qubit in range(number_of_qubits):
#     if qubit % 2 != 0:
#         print("Applying X gate to qubit", qubit)

# #### Ex. 9
# number_of_qubits = 6
# for qubit in range(number_of_qubits):
#     if qubit % 2 == 0:
#         print("Applying X gate to qubit", qubit)

##### Ex. 10
# number_of_qubits = 11
# for qubit in range(number_of_qubits):
#     if qubit % 2 == 0:
#         print("Applying H gate to qubit", qubit)
#     else:
#         print("Applying X gate to qubit", qubit)

#### Ex. 11
number_of_qubits = 8
h_gate_count = 0
for qubit in range(number_of_qubits):
    if qubit % 2 == 0:
        h_gate_count += 1
        print("Applying H gate to qubit", qubit)
print("Total H gates:", h_gate_count)
