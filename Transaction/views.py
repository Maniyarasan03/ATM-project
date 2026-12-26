from django.shortcuts import render
from .forms import Depositform,Withdrawform,Transferform
from Account.models import Account
from .models import Transaction
from django.http import HttpResponse
from django.contrib import messages
# Create your views here.

def Deposit(request):
    if request.method == 'POST':
        form=Depositform(request.POST)
        if form.is_valid():
            amount=form.cleaned_data['amount']

            account=request.session.get('account_id')
            deposit=Account.objects.get(id=account)
            deposit.balance+=amount
            deposit.save()

            Transaction.objects.create(
                account=deposit,
                transaction_type='Deposit',
                amount=amount
            )
            messages.success(request,'Deposit Successfully')

    form=Depositform()
    return render(request,'deposit.html',{'forms':form})

def Transfer(request):
    if request.method == 'POST':
        form=Transferform(request.POST)
        if form.is_valid():
            rec_acc_number=form.cleaned_data['rec_acc_number']
            amount=form.cleaned_data['amount']

            acc=request.session.get('account_id')
            sender=Account.objects.get(id=acc)

            receiver=Account.objects.filter(
                acc_number=rec_acc_number
            ).first()

            if not receiver:
                messages.error(request,'Invalid Reciver')
            else:
                if sender.balance>=amount:
                    sender.balance-=amount
                    sender.save()

                    receiver.balance+=amount
                    receiver.save()

                    Transaction.objects.create(
                        account=sender,
                        transaction_type='Transfer',
                        amount=amount
                     )
                    Transaction.objects.create(
                        account=receiver,
                        transaction_type='Received',
                        amount=amount

                    )
                    messages.success(request,'Transfer Successfully')
                else:
                    messages.error(request,'Insufficent Balance')

    form=Transferform()
    return render(request,'transfer.html',{'forms':form})

def Transaction_histry(request):
    acc=request.session.get('account_id')
    account=Account.objects.get(id=acc)
    histry=Transaction.objects.filter(account=account)
    return render(request,'histry.html',{'histry':histry})

def Withdraw(request):
    if request.method == 'POST':
        form=Withdrawform(request.POST)
        if form.is_valid():
            amount=form.cleaned_data['amount']

            account=request.session.get('account_id')
            withdraw=Account.objects.get(id=account)
            withdraw.balance-=amount
            withdraw.save()

            Transaction.objects.create(
                account=withdraw,
                transaction_type='Withdraw',
                amount=amount
            )
            messages.success(request,'Withdraw Successfully')

    form=Withdrawform()
    return render(request,'withdraw.html',{'forms':form})

