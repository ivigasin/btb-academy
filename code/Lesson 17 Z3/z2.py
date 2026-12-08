from z3 import *

a, b, x = Ints("a b x")
a2, b2 = a - x, b + x              # the transfer
post = And(a2 >= 0, a2 + b2 == a + b)

pre = And(a >= 0, b >= 0, x > 0, x <= a)
prove(Implies(pre, post))

weak = And(a >= 0, b >= 0, x > 0)  # forgot x <= a
prove(Implies(weak, post))
