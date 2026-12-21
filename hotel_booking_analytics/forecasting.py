def moving_average(series,window=3):
    if not series: return []
    out=[]
    for i in range(len(series)):
        chunk=series[max(0,i-window+1):i+1]; out.append(round(sum(chunk)/len(chunk),4))
    return out
def exponential_smoothing(series,alpha=0.3):
    if not series: return []
    out=[float(series[0])]
    for v in series[1:]: out.append(round(alpha*v+(1-alpha)*out[-1],4))
    return out
def linear_trend(series):
    n=len(series)
    if n<2: return {"slope":0.0,"intercept":float(series[0]) if series else 0.0}
    xs=list(range(n)); mx=sum(xs)/n; my=sum(series)/n
    den=sum((x-mx)**2 for x in xs); slope=sum((x-mx)*(y-my) for x,y in zip(xs,series))/den if den else 0
    return {"slope":round(slope,4),"intercept":round(my-slope*mx,4)}
def forecast_next(series,steps=7,method="trend"):
    if not series: return [0.0]*steps
    if method=="ma":
        base=moving_average(series,3)[-1]; return [round(base,2)]*steps
    if method=="es":
        base=exponential_smoothing(series)[-1]; return [round(base,2)]*steps
    t=linear_trend(series); n=len(series)
    return [round(max(0,t["intercept"]+t["slope"]*(n+i)),2) for i in range(steps)]
def pickup_curve(bookings):
    buckets={"0-1":0,"2-7":0,"8-30":0,"31-90":0,"90+":0}
    for b in bookings:
        d=b.lead_days
        k="0-1" if d<=1 else "2-7" if d<=7 else "8-30" if d<=30 else "31-90" if d<=90 else "90+"
        buckets[k]+=1
    return buckets
def mape(actual,predicted):
    pairs=[(a,p) for a,p in zip(actual,predicted) if a]
    return round(sum(abs(a-p)/abs(a) for a,p in pairs)/len(pairs),4) if pairs else 0.0
