import json, csv, io
from pathlib import Path
from .models import RoomType, Room, Guest, Booking, RatePlan
from .inventory import Inventory
def inventory_to_dict(inv):
    return {"room_types":[v.to_dict() for v in inv.room_types.values()],"rooms":[v.to_dict() for v in inv.rooms.values()],
            "guests":[v.to_dict() for v in inv.guests.values()],"rate_plans":[v.to_dict() for v in inv.rate_plans.values()],
            "bookings":[v.to_dict() for v in inv.bookings.values()],
            "blocks":[{"room":b["room"],"start":b["start"].isoformat(),"end":b["end"].isoformat(),"reason":b["reason"]} for b in inv.blocks]}
def inventory_from_dict(d):
    from datetime import date
    inv=Inventory()
    for x in d.get("room_types",[]): x=dict(x); x["amenities"]=tuple(x.get("amenities",[])); inv.add_room_type(RoomType(**x))
    for x in d.get("rooms",[]): inv.add_room(Room(**x))
    for x in d.get("guests",[]): inv.add_guest(Guest(**x))
    for x in d.get("rate_plans",[]): inv.add_rate_plan(RatePlan(**x))
    for x in d.get("blocks",[]): inv.block_room(x["room"],date.fromisoformat(x["start"]),date.fromisoformat(x["end"]),x.get("reason",""))
    for x in d.get("bookings",[]):
        b=Booking.from_dict(x)
        # bypass availability for cancelled/historical load order issues by direct insert if conflict only for inactive
        try: inv.add_booking(b)
        except Exception:
            if b.is_active(): raise
            inv.bookings[b.booking_id]=b
    return inv
def save_json(inv,path): Path(path).write_text(json.dumps(inventory_to_dict(inv),indent=2)); return str(path)
def load_json(path): return inventory_from_dict(json.loads(Path(path).read_text()))
def bookings_to_csv(bookings):
    buf=io.StringIO(); rows=[b.to_dict() for b in bookings]
    if not rows: return ""
    w=csv.DictWriter(buf,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows); return buf.getvalue()
def export_csv(bookings,path): Path(path).write_text(bookings_to_csv(bookings)); return str(path)
