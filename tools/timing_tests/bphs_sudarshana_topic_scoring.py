"""Generic vectorized Sudarshana house-topic diagnostics.

This is an experimental exposure adapter, not a claim that BPHS prescribes
an event classifier or a particular aggregation across reference rings.
"""
from __future__ import annotations

import numpy as np
from bphs_sudarshana import SIGN_LORDS, OUTCOME_READINGS, SEQUENCE_POLICIES
from bphs_sudarshana_entry import BODIES, HOUSE_TOPICS, NATURE_POLICIES, MERCURY_POLICIES
from bphs_planetary_friendship import EXALTATION, PLANETS

AGGREGATIONS = ("lagna_only", "any_admitted_ring", "all_admitted_rings")
PLANET_INDEX = {p:i for i,p in enumerate(BODIES)}


def topic_houses(topics):
    """One Boolean house-membership row per event's neutral topic."""
    known={topic for ts in HOUSE_TOPICS.values() for topic in ts}
    if not topics or any(t not in known for t in topics):
        raise ValueError("nonempty known house topics required")
    return np.asarray([[t in HOUSE_TOPICS[h] for h in range(1,13)] for t in topics], dtype=bool)


def active_signs(natal_signs, lagna, month_indices, *, level, sequence_policy):
    """Return active signs on the admitted rings for exact month indices.

    Annual indices must be multiples of twelve. Clock projection is external.
    The formula is equivalent to periods_at's annual/monthly recursion.
    """
    if set(natal_signs)!=set(BODIES) or any(type(v) is not int or not 0<=v<12 for v in natal_signs.values()):
        raise ValueError("complete valid natal sign mapping required")
    if type(lagna) is not int or not 0<=lagna<12:
        raise ValueError("invalid Lagna sign")
    i=np.asarray(month_indices)
    if i.ndim!=1 or not len(i) or i.dtype.kind not in "iu" or np.any(i<0):
        raise ValueError("nonnegative integral month indices required")
    if level not in ("dasha","antardasha") or sequence_policy not in SEQUENCE_POLICIES:
        raise ValueError("unsupported level or sequence policy")
    anchors=[lagna,natal_signs["Moon"],natal_signs["Sun"]]
    if len(set(anchors))!=3: anchors=anchors[:1]
    annual=(i[:,None]//12+np.asarray(anchors)[None,:])%12
    if level=="dasha":
        if np.any(i%12) or sequence_policy!="parent_sign":
            raise ValueError("annual indices and representative policy required")
        return annual
    if sequence_policy=="parent_sign": origin=annual
    elif sequence_policy=="natal_ring": origin=np.broadcast_to(anchors,annual.shape)
    else:
        lord_signs=np.asarray([natal_signs[p] for p in SIGN_LORDS])
        origin=lord_signs[annual]
    return (origin+i[:,None]%12)%12


def topic_masks(longitudes, houses, *, outcome_reading, nature_policy, mercury_policy):
    """Three Boolean arrays [entry, active sign, event topic].

    Input longitudes are sidereal in the exact BODIES order. Placement rules
    duplicate the scalar source adapter only for vectorized execution; tests
    compare every active sign against the scalar adapter. Occupancy is a
    neutral diagnostic; positive/adverse preserve conflicts and exclude the
    separately recorded majority diagnostic.
    """
    x=np.asarray(longitudes,dtype=float)
    h=np.asarray(houses,dtype=bool)
    if x.ndim!=2 or x.shape[1]!=len(BODIES) or not len(x) or not np.isfinite(x).all() or np.any((x<0)|(x>=360)):
        raise ValueError("complete finite sidereal longitude matrix required")
    if h.ndim!=2 or h.shape[1]!=12 or not len(h) or not np.all(h.any(axis=1)):
        raise ValueError("nonempty topic/house matrix required")
    if outcome_reading not in OUTCOME_READINGS or nature_policy not in NATURE_POLICIES or mercury_policy not in MERCURY_POLICIES:
        raise ValueError("explicit registered reading and nature policies required")
    signs=(x//30).astype(np.int8)
    nat=np.zeros(signs.shape,dtype=np.int8)
    for p in ("Sun","Mars","Saturn","Rahu","Ketu"):nat[:,PLANET_INDEX[p]]=-1
    for p in ("Jupiter","Venus"):nat[:,PLANET_INDEX[p]]=1
    phase=(x[:,PLANET_INDEX["Moon"]]-x[:,PLANET_INDEX["Sun"]])%360
    nat[:,PLANET_INDEX["Moon"]]=np.where((phase>0)&(phase<180),1,np.where(phase>180,-1,0))
    if mercury_policy=="same_sign_malefic_sensitivity":
        mer=PLANET_INDEX["Mercury"]
        same=signs==signs[:,mer,None]
        same[:,mer]=False
        nat[:,mer]=np.where(np.any(same&(nat==-1),axis=1),-1,
                            np.where(np.any(same&(nat==0),axis=1),0,1))
    anchor=np.arange(12)[None,:,None]
    ring_houses=(signs[:,None,:]-anchor)%12
    occupants=ring_houses[:,:,:,None]==np.arange(12)[None,None,None,:]
    n=np.broadcast_to(nat[:,None,:],ring_houses.shape).copy()
    if nature_policy=="chapter74_sun_exaltation_sensitivity":
        sun=PLANET_INDEX["Sun"]
        n[:,:,sun]=np.where(ring_houses[:,:,sun]==0,1,-1)
        for p in PLANETS:
            j=PLANET_INDEX[p]
            exempt=(n[:,:,j]==-1)&(signs[:,j,None]==EXALTATION[p])
            n[:,:,j]=np.where(exempt,0,n[:,:,j])
    b=np.any(occupants&(n[:,:,:,None]==1),axis=2)
    m=np.any(occupants&(n[:,:,:,None]==-1),axis=2)
    occ=np.any(occupants,axis=2)
    if outcome_reading=="english_rendering":
        bp=np.asarray([i not in (6,12) for i in range(1,13)])
        bn=~bp
        node_harm=occ&~np.any(occupants[:,:,:len(PLANETS),:],axis=2)
    else:
        bp=np.asarray([i in (1,4,5,6,7,8,9,10,12) for i in range(1,13)])
        bn=np.zeros(12,dtype=bool)
        node_harm=occupants[:,:,PLANET_INDEX["Rahu"],:]
    mp=np.asarray([i in (3,6,11) for i in range(1,13)])
    pos=(b&bp)|(m&mp)
    adv=(b&bn)|node_harm
    def match(a):
        return np.any(a[:,:,:,None]&h.T[None,None,:,:],axis=2)
    return match(occ),match(pos),match(adv)


def aggregate(mask, signs, policy):
    """Select active signs and aggregate per-event predicates over rings."""
    a=np.asarray(mask,dtype=bool); s=np.asarray(signs)
    if a.ndim!=3 or a.shape[1]!=12 or s.ndim!=2 or s.shape[0]!=a.shape[0] or s.shape[1] not in (1,3) or s.dtype.kind not in "iu" or np.any((s<0)|(s>=12)):
        raise ValueError("invalid topic mask or active-sign array")
    if policy not in AGGREGATIONS:
        raise ValueError("explicit ring aggregation required")
    selected=a[np.arange(len(a))[:,None],s,:]
    if policy=="lagna_only":return selected[:,0,:]
    if policy=="any_admitted_ring":return selected.any(axis=1)
    return selected.all(axis=1)
