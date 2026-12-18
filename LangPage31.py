#!/usr/bin/python

# Problems from "Calculus of Several Variables" by Serge Lang

import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "../"
sys.path.append(str(target_dir))


import lp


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
