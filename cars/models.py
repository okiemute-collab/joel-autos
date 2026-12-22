from django.db import models

# Create your models here.

class Car(models.Model):
    name=models.CharField(max_length=100)
    brand=models.CharField(max_length=100)
    colour=models.CharField(max_length=50)
    year=models.IntegerField()
    price=models.DecimalField(max_digits=12,decimal_places=2)
    description=models.TextField()
    model = models.CharField(max_length=100, blank=True)
    condition = models.TextField(max_length=50, blank=True)
    mileage = models.IntegerField(null=True, blank=True)
    seller_name = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    image=models.ImageField(upload_to='car_images/')

    class Meta:
      verbose_name_plural="Car"

    def __str__(self):
     return f"{self.name}"
