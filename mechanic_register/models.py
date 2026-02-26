from django.db import models

# Create your models here.
class MechanicRegister(models.Model):
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    whatsapp_number = models.CharField(max_length=20)
    latitude = models.FloatField(default=None, null=True)
    longitude = models.FloatField(default=None, null=True)
    shop_address = models.CharField(max_length=600)
    shop_name = models.CharField(max_length=400)
    cars = 'car-mechanic'
    bikes = 'bikes-mechanic'
    mechanic_type_choices = [(cars, 'car-mechanic'), (bikes, 'bike-mechanic')]
    mechanic_type = models.CharField(max_length=200,choices=mechanic_type_choices, default=cars)
    work_time = models.IntegerField()

    def __str__(self):
        return self.username + '  ' + self.mechanic_type + '  ' + self.shop_address