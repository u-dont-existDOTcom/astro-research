"""Source-defined BodyGraph and Pulse coordinates; exploratory timing diagnostics."""
import numpy as np

SCOPES={"all":tuple(range(13)),"sun_earth":(0,11),"slow_nodes":(5,6,7,8,9,10,12)}
SPHERES={"lifes_work":("personality","sun"),"evolution":("personality","earth"),
         "radiance":("design","sun"),"purpose":("design","earth")}

def hd_curves(natal_gates,transit,channels,centers):
    """The 13 columns follow the existing techniques.TGATE carrier order."""
    tg=np.asarray(transit)
    if tg.ndim!=2 or tg.shape[1]!=13 or np.any((tg<1)|(tg>64)):
        raise ValueError("daily 13-carrier gate table required")
    n=set(natal_gates)
    if any(g not in range(1,65) for g in n):raise ValueError("invalid natal gate")
    natal_defined={c for a,b,x,y in channels if a in n and b in n for c in (x,y)}
    out={}
    for scope,cols in SCOPES.items():
        t=tg[:,cols]
        gate={g:(t==g).any(axis=1) for g in range(1,65)}
        union={g:np.ones(len(t),bool) if g in n else v for g,v in gate.items()}
        new_center={c:np.zeros(len(t),bool) for c in centers}
        new_channels=np.zeros(len(t),int)
        mixed=np.zeros(len(t),int)
        solely_transit=np.zeros(len(t),int)
        for a,b,x,y in channels:
            if a in n and b in n:continue
            active=union[a]&union[b]
            new_channels+=active
            if (a in n)!=(b in n):mixed+=active
            else:solely_transit+=active
            for c in (x,y):
                if c not in natal_defined:new_center[c]|=active
        prefix="hd_overlay/"+scope+"/"
        out.update({prefix+"new_center/"+str(c):v for c,v in new_center.items()})
        out.update({prefix+"new_channel_count":new_channels,prefix+"mixed_count":mixed,
                    prefix+"solely_transit_count":solely_transit,
                    prefix+"new_center_count":sum(new_center.values(),np.zeros(len(t),int))})
    return out

def pulse_curves(activations,sun_gate,sun_line):
    gate=np.asarray(sun_gate);line=np.asarray(sun_line)
    if gate.shape!=line.shape or gate.ndim!=1 or not np.isin(gate,np.arange(1,65)).all() or not np.isin(line,np.arange(1,7)).all():
        raise ValueError("matched daily Sun gate and line required")
    out={}
    for sphere,(side,body) in SPHERES.items():
        matches=[a for a in activations if a["side"]==side and a["body"]==body]
        if len(matches)!=1:raise ValueError("one activation per sphere required")
        a=matches[0];p="gene_keys_pulse/"+sphere
        out[p+"/key"]=gate==a["gate"]
        out[p+"/key_line"]=out[p+"/key"]&(line==a["line"])
    for mode in ("key","key_line"):
        out["gene_keys_pulse/any_activation_sphere/"+mode]=np.logical_or.reduce([out["gene_keys_pulse/"+s+"/"+mode] for s in SPHERES])
    return out

def roster(centers):
    return [f"hd_overlay/{s}/{k}" for s in SCOPES
            for k in [*(f"new_center/{c}" for c in centers),"new_channel_count","mixed_count","solely_transit_count","new_center_count"]]+[
            f"gene_keys_pulse/{s}/{k}" for s in (*SPHERES,"any_activation_sphere") for k in ("key","key_line")]
