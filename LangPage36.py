#!/usr/bin/python

# Problems from "Calculus of Several Variables" by Serge Lang

import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "./"
sys.path.append(str(target_dir))


import lp
import sympy

# problem 1 (a)

P1 = lp.Vec(3)
P2 = lp.Vec(3)

P1.vals = [1.0,3.0,-1.0]
P2.vals = [-4.0,1.0,2.0]

line = lp.paramLine(P1,P2)
line.startPoint.print()
print("+")
print("t")
print("*")
line.A.print()
print()
# book agrees


# problem 4 (a)
P = lp.Vec(3)
Q = lp.Vec(3)
P.vals=[1.0,3.0,-1.0]
Q.vals=[-4.0,5.0,2.0]

line2 = lp.paramLine(P,Q)
line2.eval(1.0/2.0).toColMatrix().printAsRat()
# book agrees