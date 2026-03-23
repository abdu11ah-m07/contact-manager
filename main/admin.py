from django.contrib import admin
from . import models
from .models import Contact
from .forms import Image
# Register your models here.

class YourModelAdmin(admin.ModelAdmin):
    form = Image
    list_display = ['id','image']

admin.site.register(models.Contact)