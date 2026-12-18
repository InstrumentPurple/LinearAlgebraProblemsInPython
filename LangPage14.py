#!/usr/bin/python

# Problems from "Calculus of Several Variables" by Serge Lang

import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "../"
sys.path.append(str(target_dir))


import lp

#problem 1
A = lp.LocatedVec(2)
B = lp.LocatedVec(2)
A.set([1,-1],[4,3])
B.set([-1,5],[5,2])


print(A.eq(B)) #book agrees

# problem 2

A.set([1,4],[-3,5])
B.set([5,7],[1,8])
print(A.eq(B)) #book agrees



# problem 5

A.set([1,-1],[4,3])
B.set([-1,5],[7,1])
print(A.isParallel(B)) #book agrees

# problem 6
A.set([1,4],[-3,5])
B.set([5,7],[9,6])
print(B.isParallel(A)) #book agrees






