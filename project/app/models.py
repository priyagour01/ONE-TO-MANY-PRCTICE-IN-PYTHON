from django.db import models


# Create your models here.

class Department(models.Model):
    d_name = models.CharField(max_length=50,unique=True)

class Student1(models.Model):
    name =models.CharField(max_length=50)
    email =models.EmailField()
    contact =models.IntegerField()
    d_name = models.ForeignKey(Department,on_delete=models.PROTECT,related_name='dep_info')

    def __str__(self):
        return self.name 
    
class Fuel(models.Model):
    fuel_name = models.CharField(max_length=50,unique=True)


class Vehical(models.Model):
    v_name = models.CharField(max_length=50,)
    fuel_name = models.ManyToManyField(Fuel,related_name='vehical')
    def __str__(self):
        return self.v_name 
    