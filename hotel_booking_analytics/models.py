from dataclasses import dataclass, field, asdict
from datetime import date
from enum import Enum
class BookingStatus(str,Enum):
    PENDING="pending"; CONFIRMED="confirmed"; CHECKED_IN="checked_in"; CHECKED_OUT="checked_out"; CANCELLED="cancelled"; NO_SHOW="no_show"
class Channel(str,Enum):
    DIRECT="direct"; OTA="ota"; CORPORATE="corporate"; WALK_IN="walk_in"; PHONE="phone"; AGENT="agent"
@dataclass
class RoomType:
    code:str; name:str; capacity:int; base_rate:float; amenities:tuple=()
    def to_dict(self): d=asdict(self); d['amenities']=list(self.amenities); return d
@dataclass
class Room:
    number:str; room_type:str; floor:int=1; out_of_order:bool=False
    def to_dict(self): return asdict(self)
@dataclass
class Guest:
    guest_id:str; name:str; email:str=""; country:str=""; loyalty_tier:str="none"; segment:str="leisure"
    def to_dict(self): return asdict(self)
@dataclass
class Booking:
    booking_id:str; guest_id:str; room_number:str; room_type:str; check_in:date; check_out:date
    nightly_rate:float; guests:int=1; channel:str="direct"; status:str="confirmed"
    booked_on:date=None; promo:str=""; extras:float=0.0; taxes_rate:float=0.12
    @property
    def nights(self): return (self.check_out-self.check_in).days
    @property
    def room_revenue(self): return round(self.nightly_rate*self.nights,2)
    @property
    def total(self): return round((self.room_revenue+self.extras)*(1+self.taxes_rate),2)
    @property
    def lead_days(self): return (self.check_in-self.booked_on).days if self.booked_on else 0
    def overlaps(self, start, end): return self.check_in < end and start < self.check_out
    def is_active(self): return self.status in ("pending","confirmed","checked_in")
    def to_dict(self):
        d=asdict(self)
        for k in ("check_in","check_out","booked_on"):
            if d[k]: d[k]=d[k].isoformat()
        d.update(nights=self.nights,room_revenue=self.room_revenue,total=self.total,lead_days=self.lead_days)
        return d
    @classmethod
    def from_dict(cls,d):
        d=dict(d)
        for k in ("nights","room_revenue","total","lead_days"): d.pop(k,None)
        for k in ("check_in","check_out","booked_on"):
            if d.get(k): d[k]=date.fromisoformat(d[k])
        return cls(**d)
@dataclass
class RatePlan:
    code:str; name:str; multiplier:float=1.0; refundable:bool=True; breakfast:bool=False; min_stay:int=1
    def to_dict(self): return asdict(self)
