from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import Accountform,Loginform,Changepinform
from .models import Account
from django.contrib import messages

# Create your views here.

def Register(request):
    if request.method == 'POST':
        form=Accountform(request.POST)
        if form.is_valid():
            data=form.cleaned_data
            name=data['name']
            acc_number=data['acc_number']
            pin=data['pin']
            confirm_pin=data['confirm_pin']
            balance=data['balance']

            if pin == confirm_pin:
                Account.objects.create(
                     name=name,
                     acc_number=acc_number,
                     pin=pin,
                     confirm_pin=confirm_pin,
                     balance=balance
            )
            else:
                messages.error(request,'Pin Doesnot Matching')
    form=Accountform()
    return render(request,'register.html',{'forms':form})

def Login(request):
    if request.method == 'POST':
        form=Loginform(request.POST)
        if form.is_valid():
            number=form.cleaned_data['acc_number']
            pin=form.cleaned_data['pin']
            confirm_pin=form.cleaned_data['confirm_pin']

            if pin == confirm_pin:
                 user=Account.objects.filter(
                      acc_number=number,
                      pin=pin
                ).first()
                 if user:
                     request.session['account_id']=user.id
                     messages.success(request,'Login Successfully')
                     return redirect('dashboard')
                 else:
                     messages.error(request,'Enter Coreect Number')
            else:
                messages.error(request,'Pin Doesnot Matching')
    form=Loginform()
    return render(request,'login.html',{'forms':form})

def Dashboard(request):
    account=request.session.get('account_id')
    dashboard=Account.objects.get(id=account)
    return render(request,'dashboard.html',{'dash':dashboard})

def Balance_check(request):
    account=request.session.get('account_id')
    balance=Account.objects.get(id=account)
    return render(request,'balance.html',{'balance':balance})

def details(request):
    account=request.session.get('account_id')
    details=Account.objects.get(id=account)
    return render(request,'details.html',{'details':details})

def Change_pin(request):
    if request.method == 'POST':
        form=Changepinform(request.POST)
        if form.is_valid():
            acc_num=form.cleaned_data['acc_number']
            old_pin=form.cleaned_data['old_pin']
            new_pin=form.cleaned_data['new_pin']
            confirm_pin=form.cleaned_data['confirm_pin']

            account=Account.objects.filter(
                acc_number=acc_num,
                pin=old_pin
            ).first()

            if not account:
                messages.error(request,'Invalid Account Number and Pin')

            elif new_pin == confirm_pin:
                account.pin=new_pin
                account.save()
                messages.success(request,'Pin Changes Successfully')
            else:
                messages.error(request,'Pin Doesnot Match')

    form=Changepinform()
    return render(request,'changepin.html',{'forms':form})

def logout(request):
    request.session.flush()
    return redirect('login')
