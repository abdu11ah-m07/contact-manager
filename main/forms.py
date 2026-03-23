from django import forms
from .models import Contact

class Image(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['image']