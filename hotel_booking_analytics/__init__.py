"""Hotel Booking Analytics."""
__version__="1.0.0"
from .api import HotelAPI
from .inventory import Inventory
from .models import Booking, Guest, Room, RoomType
__all__=["HotelAPI","Inventory","Booking","Guest","Room","RoomType","__version__"]
