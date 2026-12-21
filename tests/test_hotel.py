import unittest, tempfile, os, json
from datetime import date, timedelta
from hotel_booking_analytics import HotelAPI
from hotel_booking_analytics.models import *
from hotel_booking_analytics.inventory import Inventory
from hotel_booking_analytics.pricing import *
from hotel_booking_analytics.analytics import *
from hotel_booking_analytics.forecasting import *
from hotel_booking_analytics.segmentation import *
from hotel_booking_analytics.risk import *
from hotel_booking_analytics.persistence import *
from hotel_booking_analytics.reporting import render
from hotel_booking_analytics.errors import *
from hotel_booking_analytics.utils import *
from hotel_booking_analytics.sample_data import build_demo
from hotel_booking_analytics.cli import main as cli_main

def small():
    inv=Inventory(); inv.add_room_type(RoomType("STD","Standard",2,100)); inv.add_room_type(RoomType("STE","Suite",4,300))
    inv.add_room(Room("101","STD")); inv.add_room(Room("102","STD")); inv.add_room(Room("201","STE",2))
    inv.add_guest(Guest("G1","A","a@example.com","EG","gold","business")); inv.add_guest(Guest("G2","B","b@example.com"))
    return inv
def bk(inv,bid="B1",room="101",ci=date(2026,7,10),nights=3,rate=100,**kw):
    b=Booking(bid,kw.pop("guest","G1"),room,inv.rooms[room].room_type if room in inv.rooms else "STD",ci,ci+timedelta(days=nights),rate,booked_on=ci-timedelta(days=30),**kw)
    return inv.add_booking(b)

class TestModels(unittest.TestCase):
    def test_nights(self): self.assertEqual(bk(small()).nights,3)
    def test_revenue(self): self.assertEqual(bk(small()).room_revenue,300)
    def test_total_tax(self): self.assertAlmostEqual(bk(small()).total,336)
    def test_lead(self): self.assertEqual(bk(small()).lead_days,30)
    def test_overlap(self):
        b=bk(small()); self.assertTrue(b.overlaps(date(2026,7,12),date(2026,7,14))); self.assertFalse(b.overlaps(date(2026,7,13),date(2026,7,15)))
    def test_to_dict(self): self.assertEqual(bk(small()).to_dict()["nights"],3)
    def test_from_dict(self):
        b=bk(small()); self.assertEqual(Booking.from_dict(b.to_dict()).booking_id,"B1")
    def test_active(self): self.assertTrue(bk(small()).is_active())
    def test_roomtype_dict(self): self.assertEqual(RoomType("X","X",2,10,("wifi",)).to_dict()["amenities"],["wifi"])
    def test_status_enum(self): self.assertEqual(BookingStatus.CONFIRMED.value,"confirmed")
class TestInventory(unittest.TestCase):
    def test_double_booking(self):
        inv=small(); bk(inv)
        with self.assertRaises(ConflictError): bk(inv,"B2")
    def test_adjacent_ok(self):
        inv=small(); bk(inv); bk(inv,"B2",ci=date(2026,7,13)); self.assertEqual(len(inv.bookings),2)
    def test_cancel_frees(self):
        inv=small(); bk(inv); inv.cancel("B1"); bk(inv,"B2"); self.assertEqual(inv.bookings["B2"].status,"confirmed")
    def test_capacity(self):
        inv=small()
        with self.assertRaises(ValidationError): bk(inv,guests=5)
    def test_unknown_guest(self):
        inv=small()
        with self.assertRaises(NotFoundError): bk(inv,guest="GX")
    def test_unknown_room(self):
        inv=small()
        with self.assertRaises(NotFoundError): bk(inv,room="999")
    def test_bad_dates(self):
        inv=small()
        with self.assertRaises(ValidationError): bk(inv,nights=0)
    def test_available(self):
        inv=small(); bk(inv); self.assertEqual(len(inv.available_rooms(date(2026,7,10),date(2026,7,13))),2)
    def test_available_type(self):
        inv=small(); self.assertEqual(len(inv.available_rooms(date(2026,7,10),date(2026,7,13),"STE")),1)
    def test_block(self):
        inv=small(); inv.block_room("101",date(2026,7,10),date(2026,7,12))
        self.assertFalse(inv.room_available("101",date(2026,7,10),date(2026,7,11)))
    def test_occupancy_on(self):
        inv=small(); bk(inv); self.assertAlmostEqual(inv.occupancy_on(date(2026,7,11)),1/3)
    def test_calendar(self): self.assertEqual(len(small().calendar(date(2026,1,1),7)),7)
    def test_bad_email(self):
        inv=small()
        with self.assertRaises(ValidationError): inv.add_guest(Guest("G9","X","bad"))
    def test_duplicate_id(self):
        inv=small(); bk(inv)
        with self.assertRaises(ConflictError): bk(inv,"B1",room="102")
class TestPricing(unittest.TestCase):
    def test_season_peak(self): self.assertGreater(seasonal_multiplier(date(2026,7,1)),seasonal_multiplier(date(2026,1,1)))
    def test_weekend(self): self.assertEqual(weekend_multiplier(date(2026,7,10)),1.15)  # Friday
    def test_occ_mult(self): self.assertEqual(occupancy_multiplier(0.95),1.35); self.assertEqual(occupancy_multiplier(0.2),0.9)
    def test_los(self): self.assertEqual(los_discount(7),0.12); self.assertEqual(los_discount(1),0)
    def test_quote(self):
        q=quote(100,date(2026,7,10),3,0.8,"WELCOME10"); self.assertGreater(q["nightly_rate"],0); self.assertEqual(q["subtotal"],round(q["nightly_rate"]*3,2))
    def test_quote_promo_cheaper(self):
        self.assertLess(quote(100,date(2026,3,10),2,0.5,"CORP20")["nightly_rate"],quote(100,date(2026,3,10),2,0.5)["nightly_rate"])
    def test_refund_full(self): self.assertEqual(cancellation_refund(200,10),200)
    def test_refund_half(self): self.assertEqual(cancellation_refund(200,5),100)
    def test_refund_none(self): self.assertEqual(cancellation_refund(200,0),0); self.assertEqual(cancellation_refund(200,10,False),0)
class TestAnalytics(unittest.TestCase):
    def setUp(self):
        self.inv=small(); bk(self.inv,"B1",channel="direct"); bk(self.inv,"B2",room="102",channel="ota",rate=120)
        bk(self.inv,"B3",room="201",ci=date(2026,8,1),rate=300,status="cancelled")
        self.bs=list(self.inv.bookings.values())
    def test_revenue_excludes_cancelled(self): self.assertEqual(total_revenue(self.bs),660)
    def test_adr(self): self.assertEqual(adr(self.bs),110)
    def test_revpar(self): self.assertGreater(revpar(self.bs,3,30),0)
    def test_occupancy(self): self.assertAlmostEqual(occupancy_rate(self.bs,3,date(2026,7,10),date(2026,7,13)),2/3,places=3)
    def test_channel_mix(self): self.assertEqual(channel_mix(self.bs)["direct"]["count"],1)
    def test_room_mix(self): self.assertIn("STD",room_type_mix(self.bs))
    def test_lead_stats(self): self.assertEqual(lead_time_stats(self.bs)["mean"],30)
    def test_los_stats(self): self.assertEqual(los_stats(self.bs)["mean"],3)
    def test_cancel_rate(self): self.assertAlmostEqual(cancellation_rate(self.bs),1/3,places=3)
    def test_daily(self): self.assertEqual(daily_series(self.bs,date(2026,7,10),3)[0]["rooms_sold"],2)
    def test_monthly(self): self.assertIn("2026-07",monthly_revenue(self.bs))
    def test_summary_keys(self):
        s=summary(self.inv,date(2026,7,1),date(2026,8,1)); self.assertIn("revpar",s); self.assertEqual(s["active"],2)
class TestForecastSegRisk(unittest.TestCase):
    def test_ma(self): self.assertEqual(moving_average([1,2,3],3)[-1],2)
    def test_es(self): self.assertEqual(len(exponential_smoothing([1,2,3])),3)
    def test_trend(self): self.assertAlmostEqual(linear_trend([1,2,3])["slope"],1)
    def test_forecast(self): self.assertEqual(len(forecast_next([10,12,14],5)),5)
    def test_forecast_empty(self): self.assertEqual(forecast_next([],3),[0,0,0])
    def test_mape(self): self.assertEqual(mape([100],[110]),0.1)
    def test_pickup(self):
        inv=small(); bk(inv); self.assertEqual(pickup_curve(list(inv.bookings.values()))["8-30"],1)
    def test_guest_value(self):
        inv=small(); bk(inv); self.assertEqual(guest_value(list(inv.bookings.values()))["G1"]["revenue"],300)
    def test_rfm(self):
        inv=small(); bk(inv); self.assertIn("label",rfm(list(inv.bookings.values()),date(2026,7,20))["G1"])
    def test_segment(self):
        inv=small(); bk(inv); self.assertIn("business",segment_by(list(inv.bookings.values()),inv.guests))
    def test_risk_ota(self):
        inv=small(); b=bk(inv,channel="ota"); self.assertGreater(cancellation_risk(b)["risk"],0.1)
    def test_overbooking(self): self.assertEqual(overbooking_advice(100,5,0.9)["sellable"],105)
    def test_at_risk(self):
        inv=small(); bk(inv,channel="ota"); self.assertTrue(at_risk_bookings(list(inv.bookings.values()),0.2))
class TestPersistenceReportAPI(unittest.TestCase):
    def test_roundtrip(self):
        inv=build_demo(1)
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,"x.json"); save_json(inv,p); inv2=load_json(p)
            self.assertEqual(len(inv2.bookings),len(inv.bookings))
    def test_csv(self):
        inv=small(); bk(inv); self.assertIn("B1",bookings_to_csv(list(inv.bookings.values())))
    def test_reports(self):
        s=HotelAPI().summary()
        for fmt in ("text","markdown","html","json"): self.assertTrue(render(s,fmt))
    def test_api_health(self): self.assertEqual(HotelAPI().health()["status"],"ok")
    def test_api_handle(self): self.assertEqual(HotelAPI().handle("GET","/health")["status"],200)
    def test_api_404(self): self.assertEqual(HotelAPI().handle("GET","/nope")["status"],404)
    def test_api_quote(self): self.assertGreater(HotelAPI().quote("DLX",date(2026,7,10),3)["nightly_rate"],0)
    def test_api_availability(self): self.assertIsInstance(HotelAPI().availability(date(2026,3,1),2),list)
    def test_api_forecast(self): self.assertEqual(len(HotelAPI().forecast()["forecast"]),7)
    def test_demo_size(self):
        inv=build_demo(); self.assertGreaterEqual(len(inv.rooms),40); self.assertGreater(len(inv.bookings),100)
    def test_cli(self): self.assertEqual(cli_main(["health"]),0)
    def test_utils(self):
        self.assertEqual(median([1,3,2]),2); self.assertEqual(clamp(5,0,3),3); self.assertIn("%",pct(0.5))
if __name__=="__main__": unittest.main()
