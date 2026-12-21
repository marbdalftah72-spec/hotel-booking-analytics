import argparse, json
from datetime import date
from .api import HotelAPI
from .persistence import save_json, export_csv
def main(argv=None):
    p=argparse.ArgumentParser(prog="hotel-analytics",description="Hotel Booking Analytics")
    sub=p.add_subparsers(dest="cmd")
    sub.add_parser("demo"); r=sub.add_parser("report"); r.add_argument("--format",default="text",choices=["text","markdown","html","json"])
    sub.add_parser("forecast"); sub.add_parser("health"); sub.add_parser("segments"); sub.add_parser("risks")
    e=sub.add_parser("export"); e.add_argument("--out",default="hotel_export.json"); e.add_argument("--csv",default="")
    q=sub.add_parser("quote"); q.add_argument("--type",default="DLX"); q.add_argument("--nights",type=int,default=3); q.add_argument("--promo",default="")
    a=p.parse_args(argv); api=HotelAPI(); cmd=a.cmd or "demo"
    if cmd=="demo": print(api.report("text")); print(json.dumps(api.health()))
    elif cmd=="report": print(api.report(a.format))
    elif cmd=="forecast": print(json.dumps(api.forecast(),indent=2))
    elif cmd=="health": print(json.dumps(api.health(),indent=2))
    elif cmd=="segments": print(json.dumps(api.segments(),indent=2))
    elif cmd=="risks": print(json.dumps(api.risks()[:10],indent=2))
    elif cmd=="quote": print(json.dumps(api.quote(a.type,date(2026,7,10),a.nights,a.promo),indent=2))
    elif cmd=="export":
        save_json(api.inv,a.out); print(f"wrote {a.out}")
        if a.csv: export_csv(list(api.inv.bookings.values()),a.csv); print(f"wrote {a.csv}")
    return 0
if __name__=="__main__": raise SystemExit(main())
