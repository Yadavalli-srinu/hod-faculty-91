from django.db import models
class hod_model(models.Model):
    name=models.CharField(max_length=50)
    dept=models.CharField(max_length=50)
    email=models.EmailField()
    mobile=models.BigIntegerField()

class faculty_model(models.Model):
    name=models.CharField(max_length=50)
    dept=models.CharField(max_length=50)
    subject=models.CharField(max_length=50)
    email=models.EmailField()
    mobile=models.BigIntegerField()
    


