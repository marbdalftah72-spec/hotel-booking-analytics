import random
from datetime import date, timedelta
from .models import RoomType, Room, Guest, Booking, RatePlan
from .inventory import Inventory
def build_demo(seed=42):
    rng=random.Random(seed); inv=Inventory()
    for code,name,cap,rate in [("STD","Standard",2,100),("DLX","Deluxe",3,160),("STE","Suite",4,320),("FAM","Family",5,210)]:
        inv.add_room_type(RoomType(code,name,cap,rate,("wifi","tv")))
    n=101
    for code,count in [("STD",20),("DLX",12),("STE",4),("FAM",6)]:
        for _ in range(count): inv.add_room(Room(str(n),code,floor=n//100)); n+=1
    inv.add_rate_plan(RatePlan("BAR","Best Available",1.0,True,False))
    inv.add_rate_plan(RatePlan("NRF","Non-refundable",0.9,False,False))
    inv.add_rate_plan(RatePlan("BB","Bed & Breakfast",1.12,True,True))
    countries=["EG","SA","AE","GB","DE","FR","US","IT"]
    for i in range(1,81):
        inv.add_guest(Guest(f"G{i:03d}",f"Guest {i}",f"guest{i}@example.com",rng.choice(countries),
                            rng.choice(["none","silver","gold"]),rng.choice(["leisure","business","family"])))
    start=date(2026,1,1); bid=1; attempts=0
    channels=["direct","ota","corporate","walk_in","phone"]
    while bid<=220 and attempts<3000:
        attempts+=1
        room=rng.choice(list(inv.rooms.values())); rt=inv.room_types[room.room_type]
        ci=start+timedelta(days=rng.randint(0,150)); nights=rng.choice([1,2,2,3,3,4,5,7])
        co=ci+timedelta(days=nights)
        if not inv.room_available(room.number,ci,co): continue
        status="cancelled" if rng.random()<0.08 else "confirmed"
        b=Booking(f"B{bid:04d}",f"G{rng.randint(1,80):03d}",room.number,room.room_type,ci,co,
                  round(rt.base_rate*rng.uniform(0.85,1.35),2),guests=rng.randint(1,rt.capacity),
                  channel=rng.choice(channels),status=status,booked_on=ci-timedelta(days=rng.randint(0,90)),
                  extras=round(rng.choice([0,0,25,60,120]),2))
        try: inv.add_booking(b); bid+=1
        except Exception: continue
    return inv
