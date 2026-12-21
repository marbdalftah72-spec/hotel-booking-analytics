from datetime import date, timedelta
from .sample_data import build_demo
from .analytics import summary, daily_series
from .pricing import quote
from .forecasting import forecast_next, pickup_curve
from .segmentation import rfm, segment_by
from .risk import at_risk_bookings
from .reporting import render
class HotelAPI:
    def __init__(self,inventory=None): self.inv=inventory or build_demo()
    def health(self): return {"status":"ok","rooms":len(self.inv.rooms),"bookings":len(self.inv.bookings)}
    def summary(self,start=date(2026,1,1),end=date(2026,6,30)): return summary(self.inv,start,end)
    def report(self,fmt="text",**kw): return render(self.summary(**kw),fmt)
    def availability(self,check_in,nights=1,room_type=None,guests=1):
        rooms=self.inv.available_rooms(check_in,check_in+timedelta(days=nights),room_type,guests)
        return [{"number":r.number,"type":r.room_type} for r in rooms]
    def quote(self,room_type,check_in,nights,promo=""):
        rt=self.inv.room_types[room_type]
        return quote(rt.base_rate,check_in,nights,self.inv.occupancy_on(check_in),promo)
    def forecast(self,days=7):
        series=[d["revenue"] for d in daily_series(list(self.inv.bookings.values()),date(2026,1,1),60)]
        return {"history_days":len(series),"forecast":forecast_next(series,days)}
    def guests_rfm(self): return rfm(list(self.inv.bookings.values()),date(2026,6,30))
    def segments(self): return segment_by(list(self.inv.bookings.values()),self.inv.guests)
    def risks(self): return at_risk_bookings(list(self.inv.bookings.values()))
    def pickup(self): return pickup_curve(list(self.inv.bookings.values()))
    def calendar(self,start=date(2026,1,1),days=30): return self.inv.calendar(start,days)
    def handle(self,method,path,params=None):
        params=params or {}
        routes={("GET","/health"):lambda:self.health(),("GET","/summary"):lambda:self.summary(),
                ("GET","/forecast"):lambda:self.forecast(),("GET","/segments"):lambda:self.segments(),
                ("GET","/risks"):lambda:self.risks(),("GET","/pickup"):lambda:self.pickup(),
                ("GET","/calendar"):lambda:self.calendar()}
        fn=routes.get((method.upper(),path))
        if not fn: return {"status":404,"error":"not found","path":path}
        return {"status":200,"data":fn()}
