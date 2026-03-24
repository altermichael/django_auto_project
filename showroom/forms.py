from django import forms
from .models import Car, CarDetail

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['brand', 'car_model', 'year', 'price']

class CarDetailForm(forms.ModelForm):
    class Meta:
        model = CarDetail
        exclude = ['car']

