class HotelError(Exception): pass
class ValidationError(HotelError): pass
class NotFoundError(HotelError): pass
class ConflictError(HotelError): pass
class CapacityError(HotelError): pass
