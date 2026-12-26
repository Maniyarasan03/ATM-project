from django import forms
from .models import Account

class Accountform(forms.ModelForm):
    class Meta:
        model=Account
        fields='__all__'

class Loginform(forms.Form):
    acc_number=forms.IntegerField()
    pin=forms.IntegerField()
    confirm_pin=forms.IntegerField()

class Changepinform(forms.Form):
    acc_number=forms.IntegerField()
    old_pin=forms.IntegerField()
    new_pin=forms.IntegerField()
    confirm_pin=forms.IntegerField()

