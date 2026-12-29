#!/usr/bin/python

import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "./"
sys.path.append(str(target_dir))


import lp
import sympy
import math
import copy
import asciiboard

theBoard = asciiboard.Board()

A = lp.Vec(2)
A.vals=[3.0,10.0]
B = lp.Vec(2)
B.vals=[15.0,6.0]

theBoard.plotFromOrigin(A.vals)
theBoard.plotFromOrigin(B.vals)
theBoard.show()
P1 = B.scale(A.dotp(B)/B.dotp(B)) # the formula used
# is equivalent to
P2 = A.projOnto(B) # switch A and B to see how they are different Vecs

boardCopy = copy.deepcopy(theBoard)
boardCopy.plotFromOrigin(P1.vals)
theBoard.plotFromOrigin(P2.vals)
boardCopy.show()
theBoard.show()

# Observe that the projection is the closest point on the other vec.

# I want to get a bigger triangle so we shall scale each vector.
As = A.scale(1.7)
Bs = B.scale(1.7)
Ps = P1.scale(1.7)
expandedVecs = asciiboard.Board()
expandedVecs.plotFromOrigin(As.vals)
expandedVecs.plotFromOrigin(Bs.vals)
expandedVecs.plotFromOrigin(Ps.vals)
expandedVecs.show()