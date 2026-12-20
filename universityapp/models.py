from django.db import models

# Create your models here.

class University_Info(models.Model):
    uid = models.IntegerField(primary_key=True)
    uname = models.CharField(max_length=50)
    foundation_year = models.IntegerField()
    email = models.CharField(max_length=30,unique=True)
    city = models.CharField(max_length=20)
    mobile = models.BigIntegerField()
    state = models.CharField(max_length=20)
    website = models.CharField(max_length=100)
    address = models.CharField(max_length=80)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'uniinfo'