def cancellation_risk(booking):
    score=0.10; reasons=[]
    if booking.lead_days>60: score+=0.15; reasons.append("long lead time")
    if booking.channel=="ota": score+=0.15; reasons.append("OTA channel")
    if booking.nights==1: score+=0.05; reasons.append("single night")
    if booking.promo: score+=0.05; reasons.append("promo booking")
    if booking.guests>=4: score+=0.05; reasons.append("large party")
    score=min(round(score,4),0.95)
    level="high" if score>=0.4 else "medium" if score>=0.25 else "low"
    return {"booking_id":booking.booking_id,"risk":score,"level":level,"reasons":reasons}
def overbooking_advice(total_rooms,expected_cancellations,occupancy):
    buffer=int(round(expected_cancellations)) if occupancy>0.85 else 0
    return {"total_rooms":total_rooms,"suggested_overbook":buffer,"sellable":total_rooms+buffer}
def at_risk_bookings(bookings,threshold=0.25):
    return [r for r in (cancellation_risk(b) for b in bookings if b.is_active()) if r["risk"]>=threshold]
