from datetime import timedelta
from .errors import NotFoundError, ConflictError, CapacityError
from .validation import validate_dates, validate_guests, validate_email
class Inventory:
    def __init__(self):
        self.room_types={}; self.rooms={}; self.guests={}; self.bookings={}; self.rate_plans={}; self.blocks=[]
    def add_room_type(self,rt): self.room_types[rt.code]=rt; return rt
    def add_room(self,r):
        if r.room_type not in self.room_types: raise NotFoundError(f"room type {r.room_type}")
        self.rooms[r.number]=r; return r
    def add_guest(self,g): validate_email(g.email); self.guests[g.guest_id]=g; return g
    def add_rate_plan(self,p): self.rate_plans[p.code]=p; return p
    def block_room(self,number,start,end,reason="maintenance"):
        if number not in self.rooms: raise NotFoundError(number)
        validate_dates(start,end); self.blocks.append({"room":number,"start":start,"end":end,"reason":reason})
    def is_blocked(self,number,start,end):
        return any(b["room"]==number and b["start"]<end and start<b["end"] for b in self.blocks)
    def room_available(self,number,start,end,ignore=None):
        room=self.rooms.get(number)
        if not room or room.out_of_order or self.is_blocked(number,start,end): return False
        return not any(b.room_number==number and b.is_active() and b.booking_id!=ignore and b.overlaps(start,end) for b in self.bookings.values())
    def available_rooms(self,start,end,room_type=None,guests=1):
        out=[]
        for r in self.rooms.values():
            if room_type and r.room_type!=room_type: continue
            if self.room_types[r.room_type].capacity<guests: continue
            if self.room_available(r.number,start,end): out.append(r)
        return sorted(out,key=lambda x:x.number)
    def add_booking(self,b):
        validate_dates(b.check_in,b.check_out)
        if b.guest_id not in self.guests: raise NotFoundError(f"guest {b.guest_id}")
        if b.room_number not in self.rooms: raise NotFoundError(f"room {b.room_number}")
        rt=self.room_types[self.rooms[b.room_number].room_type]
        validate_guests(b.guests,rt.capacity)
        if b.booking_id in self.bookings: raise ConflictError("duplicate booking id")
        if b.is_active() and not self.room_available(b.room_number,b.check_in,b.check_out):
            raise ConflictError(f"room {b.room_number} unavailable")
        self.bookings[b.booking_id]=b; return b
    def cancel(self,bid):
        b=self.get_booking(bid); b.status="cancelled"; return b
    def get_booking(self,bid):
        if bid not in self.bookings: raise NotFoundError(bid)
        return self.bookings[bid]
    def occupancy_on(self,d):
        total=len([r for r in self.rooms.values() if not r.out_of_order])
        if not total: return 0.0
        occ=len({b.room_number for b in self.bookings.values() if b.is_active() and b.check_in<=d<b.check_out})
        return occ/total
    def calendar(self,start,days):
        return [{"date":(start+timedelta(days=i)).isoformat(),"occupancy":round(self.occupancy_on(start+timedelta(days=i)),4),
                 "available":len(self.available_rooms(start+timedelta(days=i),start+timedelta(days=i+1)))} for i in range(days)]
