from rest_framework import serializers
from .models import Complaint
class complaintserializer(serializers.ModelSerializer):
    class Meta:
        model=Complaint
        fields='__all__'