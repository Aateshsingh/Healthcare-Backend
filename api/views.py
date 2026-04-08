from rest_framework import viewsets, generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from .models import Patient, Doctor, PatientDoctorMapping
from .serializers import (
    UserSerializer, PatientSerializer, DoctorSerializer, PatientDoctorMappingSerializer
)

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]


class MappingListCreateView(generics.ListCreateAPIView):
    """
    GET /api/mappings/ - Retrieve all patient-doctor mappings.
    POST /api/mappings/ - Assign a doctor to a patient.
    """
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(patient__created_by=self.request.user)


class MappingDetailView(APIView):
    """
    GET /api/mappings/<id>/ - Interpreted as patient_id to GET all doctors mapped to the patient.
    DELETE /api/mappings/<id>/ - Interpreted as mapping_id to DELETE a specific mapping.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk, format=None):
        # Interpret pk as patient_id
        mappings = PatientDoctorMapping.objects.filter(
            patient_id=pk, 
            patient__created_by=request.user
        )
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk, format=None):
        # Interpret pk as mapping_id
        mapping = get_object_or_404(
            PatientDoctorMapping, 
            pk=pk, 
            patient__created_by=request.user
        )
        mapping.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
