from django.db import models
class Property(models.Model):
    area = models.FloatField("Area (sqm)")
    rooms = models.IntegerField("Rooms")
    age_of_property = models.IntegerField("Age (years)")
    parking = models.BooleanField("Parking", default=False)
    elevator = models.BooleanField("Elevator", default=False)
    garden = models.BooleanField("Garden", default=False)
    near_services = models.BooleanField("Near services", default=False)
    offered_price = models.FloatField("Offered price")
    location = models.CharField("Location", max_length=200)
    def calculate_base_price(self):
        base = self.area * 1000 + self.rooms * 10000
        if self.parking: base += 15000
        if self.elevator: base += 10000
        if self.garden: base += 20000
        if self.near_services: base += 12000
        depreciation = self.age_of_property * 1000
        return max(base - depreciation, 0)
    def calculated_price(self):
        return round(self.calculate_base_price(), 2)
    def verdict(self):
        calc = self.calculate_base_price()
        if self.offered_price < calc * 0.95: return "Good Deal"
        if self.offered_price > calc * 1.05: return "Too Expensive"
        return "Fair Price"
    def __str__(self): return f"{self.location} - {self.area} sqm"
