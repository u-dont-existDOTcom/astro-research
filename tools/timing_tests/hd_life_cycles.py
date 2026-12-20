"""Chart geometry for Human Design solar returns and slow-planet cycle dates."""
from math import isfinite
import numpy as np
from scipy.optimize import brentq

from .albiruni_revolutions import solar_return_offsets

SCOPES = ("personality", "design", "paired_solar", "asynchronous")
FEATURES = ("environmental", "electromagnetic", "compromise", "personal", "educational",
            "personal_node_endpoint")
SLOW = {"Saturn": 360., "Uranus": 180., "Chiron": 360.}
PASSES = ("earliest", "latest", "any")
YEAR = 365.24219


def roster():
    return ([f"hd_return/{s}/{f}" for s in SCOPES for f in FEATURES]
            + ["hd_return/design_lead"]
            + [f"hd_cycle/{planet}/{selection}" for planet in SLOW for selection in PASSES])


def design_root(moment, sun):
    """88 degrees of prior solar motion, not a fixed civil-day offset."""
    goal = (sun(moment) - 88) % 360
    def delta(j):
        return (sun(j) - goal + 180) % 360 - 180
    a, b = moment - 100, moment - 78
    if not -25 < delta(a) < 0 < delta(b) < 25:
        raise ValueError("unbracketed design moment")
    root = brentq(delta, a, b, xtol=1e-9)
    if abs(delta(root)) > 1e-7:
        raise ValueError("solar residual")
    return root


def overlay(natal, active, nodes, channels):
    """Classify channel pairs once. Environmental counts distinct new hanging gates."""
    natal, active, nodes = set(natal), set(active), set(nodes)
    if not nodes <= active:
        raise ValueError("node gate outside active set")
    both = natal | active
    used = set()
    electromagnetic = compromise = dominance = nodal = 0
    for a, b in channels:
        if a not in both or b not in both:
            continue
        used.update((a, b))
        a0, b0 = a in natal, b in natal
        if a0 and b0:
            continue
        if a0 or b0:
            if a in active and b in active:
                compromise += 1
            else:
                electromagnetic += 1
            nodal += int((b if a0 else a) in nodes)
        else:
            dominance += 1
    return (len(active - natal - used), electromagnetic, compromise,
            electromagnetic + compromise, dominance, nodal)


def station_grid(begin, stop, position, step=4.):
    """Bracket monotone segments once for each shared slow-body ephemeris."""
    if not (isfinite(begin) and isfinite(stop) and begin < stop and 0 < step <= 5):
        raise ValueError("bounded increasing sampling interval required")
    times = np.r_[np.arange(begin, stop, step), stop]
    rates = np.array([position(float(j))[1] for j in times])
    if not np.isfinite(rates).all():
        raise ValueError("invalid speed")
    def speed(t):
        return position(t)[1]
    turning = []
    for a,b,v,w in zip(times, times[1:], rates, rates[1:]):
        if v == 0:
            turning.append(a)
        elif v*w < 0:
            turning.append(brentq(speed, a, b, xtol=1e-8))
    # Retain the coarse points to unwrap the longitude robustly even on
    # long stretches without stations.
    t = np.unique(np.r_[times, turning])
    x = np.rad2deg(np.unwrap(np.deg2rad([position(float(j))[0] for j in t])))
    if not np.isfinite(x).all() or np.max(abs(np.diff(x))) >= 90:
        raise ValueError("longitude discontinuity")
    return t, x


def first_cycle_passes(birth, angle, grid, position):
    """All crossings of the target on the first unwrapped revolution."""
    t, x = grid
    if not (t[0] <= birth < t[-1] and angle in (180., 360.)):
        raise ValueError("unsupported cycle")
    start = position(birth)[0]
    goal = start + 360 * round((np.interp(birth, t, x) - start) / 360) + angle
    def delta(j):
        return (position(j)[0] - goal + 180) % 360 - 180
    z = x - goal
    roots = []
    for i in np.flatnonzero((z[:-1] * z[1:] <= 0) | (np.abs(z[:-1]) < 1e-9)):
        a,b = t[i],t[i+1]
        if b < birth:
            continue
        if abs(delta(a)) <= 1e-9:
            r = float(a)
        elif abs(delta(b)) <= 1e-9:
            r = float(b)
        elif delta(a)*delta(b) < 0:
            r = brentq(delta,a,b,xtol=1e-8)
        else:
            continue
        if abs(delta(r)) > 1e-7:
            raise ValueError("cycle root residual")
        if r > birth and (not roots or r-roots[-1] > 1e-5):
            roots.append(r)
    return roots


def pass_days(roots, edges, selection):
    """One civil bin per selected pass. With no such bin, leave unscored."""
    if selection not in PASSES:
        raise ValueError("unknown pass selection")
    sel = roots[:1] if selection=="earliest" else roots[-1:] if selection=="latest" else roots
    days = np.zeros(len(edges)-1, bool)
    for j in sel:
        i = np.searchsorted(edges,j,side="right")-1
        if 0 <= i < len(days):
            days[i] = True
    return days if days.any() else None


def active_index(boundaries, samples, sun, target):
    """Use the signed longitude at any sample within the root solver tolerance."""
    indices = np.searchsorted(boundaries,samples,side="right")-1
    at = np.searchsorted(samples,boundaries)
    for i, (j,boundary) in enumerate(zip(at,boundaries)):
        for k in (j-1,j):
            if 0 <= k < len(samples) and abs(samples[k]-boundary) < 2e-8:
                residual = (sun(samples[k])-target+180)%360-180
                indices[k] = i if residual >= 0 else i-1
    return indices


def annual(birth, samples, sun, gates, natal, channels):
    moments = np.array([birth + float(t) for t in
                        solar_return_offsets(birth, samples[-1]-birth, sun)])
    designs = np.array([design_root(j,sun) for j in moments])
    if np.any(np.diff(designs)<=0) or np.any(designs[1:]<=moments[:-1]):
        raise ValueError("invalid return ordering")
    p = active_index(moments,samples,sun,sun(birth))
    d = active_index(designs,samples,sun,(sun(birth)-88)%360)
    if p.min()<0 or np.any((d-p<0)|(d-p>1)):
        raise ValueError("outside return clock")
    a = [gates(j) for j in moments]
    b = [gates(j) for j in designs]
    if a[0][0] | b[0][0] != set(natal):
        raise ValueError("birth gate parity failure")
    result = {"hd_return/design_lead": d>p}
    def score(pair):
        return overlay(natal,*pair,channels)
    def mix(i,k):
        return (a[i][0]|b[k][0], a[i][1]|b[k][1])
    # Asynchronous overlay uses the most recent Design and Personality
    # instant separately. No Personality positions before their return.
    splits = np.unique(np.r_[0,np.flatnonzero((np.diff(p)!=0)|(np.diff(d)!=0))+1,len(p)])
    for scope in SCOPES:
        vals=np.zeros((len(FEATURES),len(samples)),int)
        for l,r in zip(splits,splits[1:]):
            i, k = p[l], d[l]
            pair = {"personality":a[i],"design":b[k],"paired_solar":mix(i,i),
                    "asynchronous":mix(i,k)}[scope]
            vals[:,l:r]=np.array(score(pair))[:,None]
        for key, v in zip(FEATURES,vals):
            result[f"hd_return/{scope}/{key}"]=v
    return result


def build_engine(times, jd, edges):
    from astro_engine import BODIES, CHANNELS, hd_state, jd_of, lon, pos
    pairs = [(c.gate_a,c.gate_b) for c in CHANNELS]
    def sun(j):
        return lon(float(j), BODIES["Sun"])
    def gates(j):
        positions = hd_state(float(j), set())["gates"]
        return ({item["gate"] for item in positions.values()},
                {positions[x]["gate"] for x in ("North Node","South Node")})
    start,end = jd_of(min(times))-1, jd_of(max(times))+65*YEAR
    grid={}
    for planet in SLOW:
        def position(j,body=BODIES[planet]):
            data=pos(float(j),body)
            return data[0],data[3]
        grid[planet]=(station_grid(start,end,position),position)
    receipts=[]
    def evaluate(chart):
        birth=chart["bj"]
        if birth>jd[0]:
            receipts.append(None)
            return dict.fromkeys(roster())
        curves=annual(birth,jd,sun,gates,chart["gates"],pairs)
        record={}
        for planet,arc in SLOW.items():
            passes=first_cycle_passes(birth,arc,*grid[planet])
            if not passes:
                raise ValueError("no first cycle crossing within numerical search interval")
            record[planet]=[float(r-birth) for r in passes]
            for selection in PASSES:
                curves[f"hd_cycle/{planet}/{selection}"]=pass_days(passes,edges,selection)
        receipts.append(record)
        return curves
    return evaluate,receipts
