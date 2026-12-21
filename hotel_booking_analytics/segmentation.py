from collections import defaultdict
def guest_value(bookings):
    agg=defaultdict(lambda:{"bookings":0,"nights":0,"revenue":0.0})
    for b in bookings:
        if b.status in ("cancelled","no_show"): continue
        a=agg[b.guest_id]; a["bookings"]+=1; a["nights"]+=b.nights; a["revenue"]=round(a["revenue"]+b.room_revenue,2)
    return dict(sorted(agg.items(),key=lambda kv:-kv[1]["revenue"]))
def rfm(bookings,reference):
    vals=guest_value(bookings); out={}
    last={}
    for b in bookings:
        if b.guest_id not in last or b.check_out>last[b.guest_id]: last[b.guest_id]=b.check_out
    for gid,v in vals.items():
        recency=(reference-last[gid]).days if gid in last else 999
        score=(5 if recency<=30 else 3 if recency<=180 else 1)+(5 if v["bookings"]>=5 else 3 if v["bookings"]>=2 else 1)+(5 if v["revenue"]>=2000 else 3 if v["revenue"]>=500 else 1)
        label="champion" if score>=13 else "loyal" if score>=9 else "regular" if score>=6 else "at_risk"
        out[gid]={**v,"recency_days":recency,"score":score,"label":label}
    return out
def segment_by(bookings,guests,field="segment"):
    agg=defaultdict(lambda:{"bookings":0,"revenue":0.0})
    for b in bookings:
        if b.status in ("cancelled","no_show"): continue
        g=guests.get(b.guest_id); key=getattr(g,field,"unknown") if g else "unknown"
        agg[key]["bookings"]+=1; agg[key]["revenue"]=round(agg[key]["revenue"]+b.room_revenue,2)
    return dict(agg)
def top_guests(bookings,n=5): return list(guest_value(bookings).items())[:n]
