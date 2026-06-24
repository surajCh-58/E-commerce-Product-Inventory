from django.db import models
class Brand(models.Model):
    name=models.CharField(max_length=50)

    def __str__(self):
        return self.name
class Product(models.Model):
    brand=models.ForeignKey(Brand,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    price=models.DecimalField(max_digits=9,decimal_places=3)
    description=models.TextField()

    def __str__(self):
        return self.name