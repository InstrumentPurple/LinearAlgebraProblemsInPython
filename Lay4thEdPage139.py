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
import asciiboard


shear = lp.Matrix(2,2) # from the book
shear.values=[[1.0,0.25],[0.0,1.0]]


strongShear = lp.Matrix(2,2)
strongShear.values=[[1.0,0.45],[0.0,1.0]]

move = lp.Vec(2)
move.vals=[10,10]

furthestCorner = lp.Vec(2)
furthestCorner.vals=[5.0,5.0]
furthestCorner = furthestCorner.add(move)

cornerTR = lp.Vec(2)
cornerTR.vals=[5.0,0.0]
cornerTR = cornerTR.add(move)

cornerBL = lp.Vec(2)
cornerBL.vals = [0.0,5.0]
cornerBL = cornerBL.add(move)

origin = lp.Vec(2)
origin = origin.add(move)

t1=shear.mul(furthestCorner.toColMatrix()).toColVec()
t2=shear.mul(cornerTR.toColMatrix()).toColVec()
t3=shear.mul(cornerBL.toColMatrix()).toColVec()
t4=shear.mul(origin.toColMatrix()).toColVec()
B1 = asciiboard.Board()
B1.plotFromOrigin(furthestCorner.vals)
B1.plotFromOrigin(cornerTR.vals)
B1.plotFromOrigin(cornerBL.vals)
B1.plotFromOrigin(origin.vals)

B2 = asciiboard.Board()
B2.plotFromOrigin(t1.vals)
B2.plotFromOrigin(t2.vals)
B2.plotFromOrigin(t3.vals)
B2.plotFromOrigin(t4.vals)
print("Box")
B1.show()
print("Box under shear")
B2.show()


B3 = asciiboard.Board()

theta = 3.1416*0.09
Rotate = lp.Matrix(2,2)
Rotate.values= [[math.cos(theta), -1.0*math.sin(theta)],
                [math.sin(theta), math.cos(theta)]]

think=lp.convertColVecsToMatrix(furthestCorner, cornerTR, cornerBL, origin)
transformed = Rotate.mul(think)
tv = lp.convertMatrixToColVecs(transformed)

for point in tv:
    B3.plotFromOrigin(point.vals)
print("rotated slightly")
B3.show()




# now use the strong shear