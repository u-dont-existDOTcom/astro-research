"""Riley Anthologies VI (6K), printed pp119–120: numerical cells only.

Separate transcription witness, not a corrected calendar or executable full
literal schedule. Formula residuals, including substantial discrepancies,
are retained rather than forcing the printed table to sum.
"""
from fractions import Fraction as F
from .valens_time_lords import WEIGHTS, PLANETS

# Transcribed (months, days, hours), each row from its own planet in sphere order.
# Source table is numerical data; full text and interpretation not reproduced.
CELLS = {
"Saturn": ((6,29,"25/4"), (2,23,"52/3"), (3,14,"47/3"), (4,12,"161/12"),
           (1,25,"39/2"), (4,19,"38/3"), (5,24,"10")),
"Jupiter": ((1,3,"47/4"), (1,11,"62/3"), (1,23,"41/2"), (0,22,"47/6"),
            (1,25,"39/2"), (2,9,"55/3"), (2,23,"69/4")),
"Mars": ((1,22,"23/3"), (2,6,"20/3"), (0,27,"131/6"), (2,9,"55/3"),
         (2,27,"5"), (3,14,"47/3"), (1,11,"62/3")),
"Sun": ((2,23,"91/4"), (1,5,"25/3"), (2,28,"107/12"), (3,20,"45/4"),
        (4,12,"53/4"), (1,23,"17/2"), (2,6,"20/3")),
"Venus": ((0,14,"106/5"), (1,7,"17/4"), (1,16,"49/4"), (1,25,"39/2"),
          (0,22,"23/3"), (0,27,"87/4"), (1,5,"25/3")),
"Mercury": ((3,3,"19/2"), (3,26,"27/4"), (4,19,"51/4"), (1,25,"39/2"),
            (2,9,"221/12"), (2,28,"107/12"), (1,7,"5")),
"Moon": ((4,25,"33/4"), (5,24,"10"), (2,9,"221/12"), (2,27,"5"),
         (3,20,"67/6"), (1,16,"49/4"), (3,26,"27/4")),
}


def printed_comparison():
    out={}
    for parent,cells in CELLS.items():
        i=PLANETS.index(parent)
        order=PLANETS[i:]+PLANETS[:i]
        out[parent]={}
        for target,(m,d,h) in zip(order,cells,strict=True):
            literal=30*m+d+F(h)/24
            nominal=F(30*WEIGHTS[parent]*WEIGHTS[target],129)
            out[parent][target]=(literal,nominal,literal-nominal)
    return out
