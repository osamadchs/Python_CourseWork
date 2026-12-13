state = ("0", 1)   #|0>
basis, amplitude = state
print(basis)
print(amplitude)
state = ("1", 1)     #|1>
basis, amplitude = state
print(basis)
print(amplitude)


 #2 Tuple for basis state
basis_states = [
     ("00"),
     ("01"),
     ("10"),
     ("11")
 ]


 # better representation
basis_states = [
     (0, 0),
     (0, 1),
     (1, 0),
     (1, 1)
 ]
state = (1, 0)
print(state[0])
print(state[1])
