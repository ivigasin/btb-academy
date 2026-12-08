from z3 import *

balance, pending, x = Ints("balance pending x")

allow_a = x <= balance             # reading A
allow_b = x <= balance + pending   # reading B

s = Solver()
s.add(balance >= 0, pending >= 0, x > 0)
s.add(allow_a != allow_b)          # they disagree
print(s.check())
print(s.model())
