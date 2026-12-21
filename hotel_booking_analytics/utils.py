def pct(x): return f"{x:.1%}"
def money(x,currency="USD"): return f"{currency} {x:,.2f}"
def clamp(x,lo,hi): return max(lo,min(hi,x))
def mean(vals): return sum(vals)/len(vals) if vals else 0.0
def median(vals):
    s=sorted(vals); n=len(s)
    if not n: return 0.0
    return s[n//2] if n%2 else (s[n//2-1]+s[n//2])/2
def chunked(seq,n):
    for i in range(0,len(seq),n): yield seq[i:i+n]
