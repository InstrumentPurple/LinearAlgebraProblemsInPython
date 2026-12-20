#!/usr/bin/python

# Problems from "Linear Algebra and It's Applications" by David C. Lay (4th edition) 

import sys
from pathlib import Path

# Add the parent or target directory to sys.path
target_dir = Path(__file__).resolve().parent.parent / "./"
sys.path.append(str(target_dir))


import lp
import sympy




def isAllInts(checkThis):
    allGood = True
    for ct in checkThis.vals:
        allGood = allGood and ct.is_integer()
    return allGood


def crayLoopIt1(idk: lp.Matrix):
    for i in range(1,30):
        got = idk.giveFreeVars([float(i)])
        if isAllInts(got):
            print(i)
            print(got)
        print()
        print()
    for i in range(1,30):
        print(-i)
        idk.giveFreeVars([float(-i)]).print()
        print()
        print()
        
def crayLoopIt2(idk: lp.Matrix):
    for i in range(1,10):
        for j in range(1, 10):
            found=idk.giveFreeVars([float(i), float(j)])
            if isAllInts(found):
                print(i,j)
                found.print()
                print()
                print()



#problem 6

# Al_2,O_3 + C_1 = Al_1 + C_1,O_2

mol1 = lp.Vec(3)
#goes Al then Oxygen then Carbon
mol1.vals = [2.0,3.0,1.0]
mol2 = lp.Vec(3)
mol2.vals = [0.0,0.0,1.0]
mol3 = lp.Vec(3)
mol3.vals = [1.0,0.0,0.0]
mol4 = lp.Vec(3)
mol4.vals = [0.0,2.0,1.0]

togetherAndMoveSide = lp.convertColVecsToMatrix(mol1,mol2, mol3.scale(-1.0), mol4.scale(-1.0))
togetherAndMoveSide.findx().scale(3.0).toColMatrix().closeInts().print() # scale by 3 to get back integers

# problem 7

# Na,H,C,O
sodmBiCarb = lp.Vec(4)
sodmBiCarb.vals = [1.0,1.0,1.0,3.0]

citric = lp.Vec(4)
citric.vals = [0.0,8.0,6.0,7.0]

sodmCitrate = lp.Vec(4)
sodmCitrate.vals=[3.0,5.0,6.0,7.0]

water = lp.Vec(4)
water.vals=[0.0,2.0,0.0,1.0]

carbonDi = lp.Vec(4)
carbonDi.vals = [0.0,0.0,1.0,2.0]

zero = lp.Vec(4)

print()
togetherAndMoveSide2 = lp.convertColVecsToMatrix(sodmBiCarb,citric,sodmCitrate.scale(-1.0),water.scale(-1.0),carbonDi.scale(-1.0),zero)
print("problem 7")
# any you'd like. looks like 3 is what Lay wanted
crayLoopIt2(togetherAndMoveSide2)


print("###################################")
print("problem example")
# example
propane = lp.Vec(3)
propane.vals = [3.0,8.0,0.0]

Ox = lp.Vec(3)
Ox.vals = [0.0,0.0,2.0]

co2 = lp.Vec(3)
co2.vals = [1.0,0.0,2.0]

water_ = lp.Vec(3)
water_.vals = [0.0,2.0,1.0]

zero_ = lp.Vec(3)

together = lp.convertColVecsToMatrix(propane, Ox, co2.scale(-1.0), water_.scale(-1.0), zero_)

print()
print()

crayLoopIt2(together)
