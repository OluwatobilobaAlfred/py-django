from django.db import models

# Create your models here.
class Tour(models.Model):
    # Define the fields for the Tour model
    # We will need the following fields: origin_country, destination_country, duration of stay and price of tour
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_nights = models.IntegerField(help_text="Duration in days")
    price = models.DecimalField(max_digits=10, decimal_places=2)
   
    # Defining the string representation of the model
    def __str__(self):
            return f"ID: {self.id}; Trip from {self.origin_country} to {self.destination_country} for {self.number_of_nights} nights Costs ${self.price   }"
    