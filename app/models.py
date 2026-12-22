from django.db import models

# Create your models here.
class Category(models.Model):
    c_name=models.CharField(max_length=20)

class Food(models.Model):
    f_name=models.CharField(max_length=30)
    price=models.IntegerField()
    quantity=models.IntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
