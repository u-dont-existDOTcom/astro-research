"""Distinct modern Maya day-sign witnesses and modern numerology clocks."""
from datetime import date
import numpy as np

ROWS = ((-14,-8,-2), (-6,0,6), (2,8,14))
NINE = tuple(sorted(i for row in ROWS for i in row))
CROSS = (-8,-6,0,6,8)
ROUND = 52 * 365
ANCHOR = date(2012,12,21)
SCALES = ("year","month","day")
BOUNDARIES = ("birthday", "following_birthday")


def day_sign(day):
    """Return (one-based numeral, zero-based sign, zero-based Haab day)."""
    delta = (day-ANCHOR).days
    return 1+(3+delta)%13, (19+delta)%20, (13*20+3+delta)%365


def shift_pair(number, sign, delta):
    return 1+(number-1+delta)%13, (sign+delta)%20


def reduce_digits(number, masters=False):
    if type(number) is not int or number < 1:
        raise ValueError("positive integer required")
    while number>9 and not (masters and number in (11,22,33)):
        number=sum(map(int,str(number)))
    return number


def pinnacles(birth):
    def master(n):
        return reduce_digits(n,True)
    m,d,y=map(master,(birth.month,birth.day,birth.year))
    a=master(m+d)
    b=master(d+y)
    levels=(a,b,master(a+b),master(m+y))
    end=36-reduce_digits(m+d+y)
    return levels,(end,end+9,end+18)


def roster():
    ids=[f"maya/path/{n:+d}" for n in NINE]
    ids += [f"maya/row/{i}" for i in (1,2,3)]
    ids += ["maya/"+name for name in ("cross","nine","span_29","age_13_35_52",
            "age_26_rows","haab","calendar_round","progressed_nine")]
    ids += [f"numerology/personal/{s}/{n}" for s in SCALES for n in range(1,10)]
    ids += [f"numerology/{mode}/{key}" for mode in BOUNDARIES for key in
            ("first_change_year","change_year","index_2","index_3","index_4",
             "matches_year","matches_month","matches_day",
             "first_prior_two","any_prior_two","first_prior_one","any_prior_one")]
    return ids


def maya_curves(days, ages):
    """Source-coordinate recurrences and distinct age-row hypotheses."""
    residue=days%260
    def returns(offsets):
        return np.isin(residue,np.array(offsets)%260)
    out={f"maya/path/{i:+d}":residue==(i%260) for i in NINE}
    for i,row in enumerate(ROWS,1):
        out[f"maya/row/{i}"]=returns(row)
    out["maya/cross"]=returns(CROSS)
    out["maya/nine"]=returns(NINE)
    out["maya/span_29"]=(residue<=14)|(residue>=246)
    for key,limits in (("age_13_35_52",(13,35,52)),("age_26_rows",(26,52,78))):
        if ages[-1]>=limits[-1]:
            out["maya/"+key]=None
        else:
            row=np.searchsorted(limits,ages,side="right")
            out["maya/"+key]=np.logical_or.reduce([(row==i)&returns(t) for i,t in enumerate(ROWS)])
    out["maya/haab"]=days%365==0
    back=(days>0)&(days%ROUND==0)
    out["maya/calendar_round"]=back if back.any() else None
    # The progressed layer appears only after a full Calendar Round.
    # There is no reported end date for this layer. Restrict to one further round.
    advanced=(days>=ROUND)&returns([i+13 for i in NINE])
    out["maya/progressed_nine"]=advanced if advanced.any() and days[-1]<2*ROUND else None
    return out


def personal(birth, year, month, day):
    def digit(n):
        return (n-1)%9+1
    py=digit(birth.day+birth.month+year)
    pm=digit(py+month)
    return py,pm,digit(pm+day)


def numerology_curves(birth, year, month, day, ages):
    values=personal(birth,year,month,day)
    levels,limits=pinnacles(birth)
    out={f"numerology/personal/{s}/{k}":x==k for s,x in zip(SCALES,values) for k in range(1,10)}
    for shift,mode in enumerate(BOUNDARIES):
        pre="numerology/"+mode+"/"
        edges=np.array(limits)+shift
        ix=np.searchsorted(edges,ages,side="right")
        current=np.array([reduce_digits(k) for k in levels])[ix]
        out[pre+"first_change_year"]=ages==edges[0]
        out[pre+"change_year"]=np.isin(ages,edges)
        # Compare the full preparatory interval and its latter half.
        for width,name in ((2,"two"),(1,"one")):
            lead=(ages[:,None]>=edges-width)&(ages[:,None]<edges)
            out[pre+"first_prior_"+name]=lead[:,0]
            out[pre+"any_prior_"+name]=lead.any(axis=1)
        for i in (2,3,4):
            out[pre+f"index_{i}"]=ix==i-1
        for name,cycle in zip(SCALES,values):
            out[pre+"matches_"+name]=current==cycle
    return out


def build_engine(dates):
    if not dates or any((b-a).days!=1 for a,b in zip(dates,dates[1:])):
        raise ValueError("unbroken civil date sequence required")
    year,month,day=(np.array([getattr(x,key) for x in dates]) for key in ("year","month","day"))
    offsets=np.arange(len(dates))
    def evaluate(chart):
        birth=chart["bdt"].date()
        if birth>dates[0]:
            return dict.fromkeys(roster())
        days=(dates[0]-birth).days+offsets
        # On nonleap years a Feb 29 birthday increments on March 1.
        age=year-birth.year-((month<birth.month)|((month==birth.month)&(day<birth.day)))
        out=maya_curves(days,age)
        out.update(numerology_curves(birth,year,month,day,age))
        return out
    return evaluate
