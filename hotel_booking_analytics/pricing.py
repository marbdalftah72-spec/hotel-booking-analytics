from datetime import date
PROMOS={"WELCOME10":0.10,"STAY3":0.15,"CORP20":0.20,"EARLY":0.12}
SEASON={1:0.85,2:0.85,3:0.95,4:1.0,5:1.05,6:1.20,7:1.30,8:1.25,9:1.05,10:1.0,11:0.90,12:1.15}
def seasonal_multiplier(d): return SEASON[d.month]
def weekend_multiplier(d): return 1.15 if d.weekday() in (4,5) else 1.0
def occupancy_multiplier(occ):
    if occ>=0.9: return 1.35
    if occ>=0.75: return 1.20
    if occ>=0.5: return 1.10
    if occ<0.3: return 0.90
    return 1.0
def los_discount(nights):
    if nights>=14: return 0.20
    if nights>=7: return 0.12
    if nights>=3: return 0.05
    return 0.0
def quote(base_rate, check_in, nights, occupancy=0.5, promo="", plan_multiplier=1.0):
    rate=base_rate*seasonal_multiplier(check_in)*weekend_multiplier(check_in)*occupancy_multiplier(occupancy)*plan_multiplier
    disc=los_discount(nights)+PROMOS.get((promo or "").upper(),0)
    disc=min(disc,0.40)
    nightly=round(rate*(1-disc),2)
    return {"nightly_rate":nightly,"nights":nights,"subtotal":round(nightly*nights,2),"discount_rate":round(disc,4),
            "seasonal":seasonal_multiplier(check_in),"weekend":weekend_multiplier(check_in),"occupancy_mult":occupancy_multiplier(occupancy)}
def cancellation_refund(total, days_before, refundable=True):
    if not refundable: return 0.0
    if days_before>=7: return round(total,2)
    if days_before>=3: return round(total*0.5,2)
    if days_before>=1: return round(total*0.25,2)
    return 0.0
