from django.db import models

# Create your models here.
class Tour(models.Model):
    #we need a origin country, we need a distination, we need the number of nights and price of the tour
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_nights = models.IntegerField()
    price = models.IntegerField()

    # this is a string representation of the tours
    def __str__(self):
        return (f"ID:{self.id}: From: {self.origin_country} To: {self.destination_country}, {self.number_of_nights} Nights costs:$ {self.price}  ")


