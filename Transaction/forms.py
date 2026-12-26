from django import forms
from .models import Transaction

class Transectionform(forms.ModelForm):
    class Meta:
        model=Transaction
        fields='__all__'

class Depositform(forms.Form):
    note=forms.CharField()
    amount=forms.DecimalField(decimal_places=2,max_digits=10)

class Transferform(forms.Form):
    rec_acc_number=forms.IntegerField(label='Receiver Account Number :')
    amount=forms.DecimalField(decimal_places=2,max_digits=10)

class Withdrawform(forms.Form):
    amount=forms.DecimalField(decimal_places=2,max_digits=10)
