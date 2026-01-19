from django.urls import path
from .views import AppointmentListCreateView, create_payment

urlpatterns = [
    path('appointments/', AppointmentListCreateView.as_view(), name='appointments'),
    path('pay/', create_payment, name='pay'),
]
