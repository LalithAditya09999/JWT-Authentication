

# Create your models here


from django.db import models
from django.contrib.auth.models import User
from django.db import models
from django.db.models import Model


class user (models.Model):


    #id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username=models.EmailField(max_length=150)
    password=models.CharField(max_length=150)
    first_name= models.CharField(max_length=150)
    last_name=models.CharField(max_length=150)
    password=models.CharField(max_length=150)

    
    def __str__(self):
            return f"{self.username}, {self.password}, {self.first_name},{self.first_name},{self.last_name},{self.password}"





    



            









