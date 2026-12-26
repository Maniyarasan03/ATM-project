from django.urls import path
from . import views

urlpatterns = [
    path('deposit/',views.Deposit,name='deposit'),
    path('histry/',views.Transaction_histry,name='histry'),
    path('transfer/',views.Transfer,name='transfer'),
    path('withdraw/',views.Withdraw,name='withdraw')
]
