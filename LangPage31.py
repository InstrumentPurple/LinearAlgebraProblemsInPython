#!/usr/bin/python

# Problems from "Calculus of Several Variables" by Serge Lang

import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "../"
sys.path.append(str(target_dir))


import lp
import sympy


#problem 3
# subscript (a)
A=lp.Vec(2)
A.vals = [2.0,-1.0]
B=lp.Vec(2)
B.vals = [-1.0,1.0]

A.projOnto(B).print()

# subscript (b)

A.vals = [-1.0,3.0]
B.vals = [0.0,4.0]
print()
A.projOnto(B).print()

#subscript (c)
A3 = lp.Vec(3)
B3 = lp.Vec(3)
A3.vals=[2.0,-1.0,5.0]
B3.vals=[-1.0,1.0,1.0]
print()
A3.projOnto(B3).print() 
# book agrees with all parts

#problem 5

print()
# subscript (a)
A.vals = [1.0,-2.0]
B.vals = [5.0,3.0]
print(A.cosBetween(B))

print()
# subscript (b)
A.vals = [-3.0,4.0]
B.vals = [2.0,-1.0]
print(A.cosBetween(B))

# book agrees


# page 32
# problem 10

# say A = (10.0,20.0)
# and
# then generally
# A dot B == A dot C
# a_0*b_0 + a_1*b_1 == a_0*c_0 + a_1*c_1
# if B = (3,5)
# and C = (50,x)
#then solve for x will find a pair that is distinct from B

a_0 = sympy.Symbol("a0")
a_1 = sympy.Symbol("a1")
b_0 = sympy.Symbol("b0")
b_1 = sympy.Symbol("b1")
c_0 = sympy.Symbol("c0")
c_1 = sympy.Symbol("c1")
# definition of dot product on both sides
eq = sympy.Eq(a_0*b_0 + a_1*b_1, a_0*c_0 + a_1*c_1).subs({a_0:10.0, a_1: 20.0, b_0:3.0, b_1: 5.0, c_0: 50.0}) # leave c_1 a symbol

print(eq)

print(sympy.solve(eq))

# C = (50.0, -18.5)
# B = (3,5)
# B != C  QED

A.vals = [10.0,20.0]
B.vals = [3.0,5.0]
C = lp.Vec(2)
C.vals = [50.0 ,-18.5]
print(A.dotp(B)==A.dotp(C))
print(B.eq(C))

# LP agrees
#book says nothing
