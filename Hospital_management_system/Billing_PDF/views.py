from django.shortcuts import render
from .serializers import InvoiceSerializer
from .models import Invoice
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .permissions import IsInvoiceAllowed
from rest_framework.response import Response
# Create your views here.


class InvoiceViewSet(ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated, IsInvoiceAllowed]

    def perform_create(self, serializer):
        serializer.save(generated_by=self.request.user)

    def get_queryset(self):
        user = self.request.user

        if user.role == 'DOCTOR':
            return Invoice.objects.filter(appointment__doctor=user)

        if user.role == 'PATIENT':
            return Invoice.objects.filter(appointment__patient=user.patientinfo)

        if user.role == 'RECEPTIONIST':
            return Invoice.objects.all()

        return Invoice.objects.none()