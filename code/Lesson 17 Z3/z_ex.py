from z3 import *
balance, pending, x = Ints("balance pending x")
s = Solver()
s.add(balance >= 0, pending >= 0, x > 0, (x <= balance) != (x <= balance + pending), pending == 0)
print("step2:", s.check())

amount, fee = Ints("amount fee")
raw = amount * 2 / 100
rule = fee == If(raw < 5, 5, If(raw > 50, 50, raw))
s = Solver(); s.add(amount > 0, rule, fee > amount)
print("step3:", s.check(), s.model() if s.check() == sat else "")
s = Solver(); s.add(amount >= 5, rule, fee > amount)
print("step4:", s.check())
