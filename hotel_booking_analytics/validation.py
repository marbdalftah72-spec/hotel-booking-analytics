from datetime import date
from .errors import ValidationError
def require(cond,msg):
    if not cond: raise ValidationError(msg)
def validate_email(e):
    if e: require("@" in e and "." in e.split("@")[-1],"invalid email")
    return e
def validate_dates(ci,co):
    require(isinstance(ci,date) and isinstance(co,date),"dates required")
    require(co>ci,"check_out must be after check_in")
    require((co-ci).days<=90,"stay too long (max 90 nights)")
def validate_rate(r): require(r>=0,"rate cannot be negative"); return float(r)
def validate_guests(n,cap): require(1<=n<=cap,f"guests must be 1..{cap}")
def slug_ok(s): return bool(s) and all(c.isalnum() or c in "-_" for c in s)
