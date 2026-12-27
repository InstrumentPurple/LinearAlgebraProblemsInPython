#!/usr/bin/python


# Problems from "Linear Algebra and It's Applications" by David C. Lay (4th edition) 


import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "./"
sys.path.append(str(target_dir))


import lp
import sympy
import math

# This page is about the classic diet problem. This is best solved
# using the simplex method but if your columns and rows are the 
# right numbers (n,n+1) then simple row reduction will yeild a
# good solution.

nonfatMilk = lp.Vec(3)
#            protein, carb, fat 
nonfatMilk.vals=[36.0,52.0,0.0]
SoyFlower = lp.Vec(3)
SoyFlower.vals=[51.0,34.0,7.0]
Whey = lp.Vec(3)
Whey.vals=[13.0,74.0,1.1]

gramsPerDay = lp.Vec(3)
gramsPerDay.vals=[33.0,45.0,3.0]


problem = lp.convertColVecsToMatrix(nonfatMilk, SoyFlower, Whey, gramsPerDay)
found = problem.findx()
found.toColMatrix().printAsRat()
print()
found.print()
