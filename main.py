from sympy import symbols
from sympy.logic.boolalg import SOPform

A, B, C = symbols('A B C')

minterms = [0, 1, 2, 5]

result = SOPform([A, B, C], minterms)

print("Simplified Expression:", result)