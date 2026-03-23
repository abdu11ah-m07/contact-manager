from django.db import models

# Create your models here.
class Contact(models.Model):
    image = models.ImageField(upload_to='contacts', blank=True,null=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField( max_length=50)
    email = models.EmailField( max_length=254)
    phone =  models.CharField(max_length=15)
    address = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.first_name
    