from collections import Counter, defaultdict
from datetime import timedelta
def active(bookings): return [b for b in bookings if b.status not in ("cancelled","no_show")]
def total_revenue(bookings): return round(sum(b.room_revenue for b in active(bookings)),2)
def adr(bookings):
    a=active(bookings); nights=sum(b.nights for b in a)
    return round(total_revenue(a)/nights,2) if nights else 0.0
def revpar(bookings,total_rooms,days):
    return round(total_revenue(bookings)/(total_rooms*days),2) if total_rooms and days else 0.0
def occupancy_rate(bookings,total_rooms,start,end):
    days=(end-start).days
    if not total_rooms or days<=0: return 0.0
    sold=0
    for b in active(bookings):
        s=max(b.check_in,start); e=min(b.check_out,end)
        if e>s: sold+=(e-s).days
    return round(sold/(total_rooms*days),4)
def channel_mix(bookings):
    c=Counter(b.channel for b in active(bookings)); t=sum(c.values()) or 1
    return {k:{"count":v,"share":round(v/t,4),"revenue":round(sum(b.room_revenue for b in active(bookings) if b.channel==k),2)} for k,v in sorted(c.items())}
def room_type_mix(bookings):
    c=Counter(b.room_type for b in active(bookings)); t=sum(c.values()) or 1
    return {k:{"count":v,"share":round(v/t,4),"revenue":round(sum(b.room_revenue for b in active(bookings) if b.room_type==k),2)} for k,v in sorted(c.items())}
def lead_time_stats(bookings):
    vals=sorted(b.lead_days for b in active(bookings))
    if not vals: return {"count":0,"mean":0,"median":0,"min":0,"max":0}
    n=len(vals); med=vals[n//2] if n%2 else (vals[n//2-1]+vals[n//2])/2
    return {"count":n,"mean":round(sum(vals)/n,2),"median":med,"min":vals[0],"max":vals[-1]}
def los_stats(bookings):
    vals=[b.nights for b in active(bookings)]
    if not vals: return {"mean":0,"distribution":{}}
    return {"mean":round(sum(vals)/len(vals),2),"distribution":dict(sorted(Counter(vals).items()))}
def cancellation_rate(bookings):
    if not bookings: return 0.0
    return round(sum(1 for b in bookings if b.status=="cancelled")/len(bookings),4)
def no_show_rate(bookings):
    if not bookings: return 0.0
    return round(sum(1 for b in bookings if b.status=="no_show")/len(bookings),4)
def daily_series(bookings,start,days):
    out=[]
    for i in range(days):
        d=start+timedelta(days=i)
        day=[b for b in active(bookings) if b.check_in<=d<b.check_out]
        out.append({"date":d.isoformat(),"rooms_sold":len(day),"revenue":round(sum(b.nightly_rate for b in day),2),
                    "arrivals":sum(1 for b in active(bookings) if b.check_in==d),
                    "departures":sum(1 for b in active(bookings) if b.check_out==d)})
    return out
def monthly_revenue(bookings):
    m=defaultdict(float)
    for b in active(bookings):
        d=b.check_in
        while d<b.check_out:
            m[d.strftime("%Y-%m")]+=b.nightly_rate; d+=timedelta(days=1)
    return {k:round(v,2) for k,v in sorted(m.items())}
def summary(inv,start,end):
    bs=list(inv.bookings.values()); days=(end-start).days
    return {"bookings":len(bs),"active":len(active(bs)),"revenue":total_revenue(bs),"adr":adr(bs),
            "revpar":revpar(bs,len(inv.rooms),days),"occupancy":occupancy_rate(bs,len(inv.rooms),start,end),
            "cancellation_rate":cancellation_rate(bs),"no_show_rate":no_show_rate(bs),
            "channel_mix":channel_mix(bs),"room_type_mix":room_type_mix(bs),
            "lead_time":lead_time_stats(bs),"los":los_stats(bs),"monthly_revenue":monthly_revenue(bs)}
