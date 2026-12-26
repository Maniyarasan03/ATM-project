from django.db import models
from Account.models import Account

# Create your models here.

class Transaction(models.Model):
    account=models.ForeignKey(Account,on_delete=models.CASCADE)
    transaction_type=models.CharField(choices=[('Deposit','Deposit'),
                                               ('Withdraw','Withdraw')])
    amount=models.DecimalField(decimal_places=2,max_digits=10)
    transaction_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.amount
