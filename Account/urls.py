from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.Register,name='register'),
    path('login/',views.Login,name='login'),
    path('dashboard/',views.Dashboard,name='dashboard'),
    path('balance/',views.Balance_check,name='balance'),
    path('logout/',views.logout,name='logout'),
    path('details',views.details,name='details'),
    path('changepin/',views.Change_pin,name='changepin')
]