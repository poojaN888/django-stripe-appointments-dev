from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Appointment
from .serializers import AppointmentSerializer
import stripe

# Stripe test key (replace with your own test key)
stripe.api_key = "sk_test_1234567890YOURKEY"

# Appointment Create/List API
class AppointmentListCreateView(generics.ListCreateAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

# Stripe mock payment endpoint
@api_view(['POST'])
def create_payment(request):
    try:
        intent = stripe.PaymentIntent.create(
            amount=5000,  # $50.00
            currency='usd',
            payment_method_types=['card']
        )
        return Response({"client_secret": intent.client_secret})
    except Exception as e:
        return Response({"error": str(e)}, status=400)
from django.shortcuts import render

# Create your views here.
