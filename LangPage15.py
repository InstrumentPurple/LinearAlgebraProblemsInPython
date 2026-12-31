#!/usr/bin/python

# Problems from "Calculus of Several Variables" by Serge Lang


import sympy

#proof of sp3
# for a scalar x we have (x*A) dot P == x*(A dot P)

# x * A
a1 = sympy.Symbol('a1')
a2 = sympy.Symbol('a2')
p1 = sympy.Symbol('p1')
p2 = sympy.Symbol('p2')
x = sympy.Symbol('x')
lhsPartLeft = (x * a1, x * a2)
lhsPartRight = (p1,p2)

# dot product to find the left hand side
lhs = lhsPartLeft[0] * lhsPartRight[0] + lhsPartLeft[1] * lhsPartRight[1]

adotp = a1*p1 + a2*p2
rhs = x*adotp

print("sp3")
print(lhs.equals(rhs))


