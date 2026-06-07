from rest_framework import serializers
from .models import FileTask

class FileTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileTask
        fields = ['id', 'status', 'file', 'result', 'created_at']
        read_only_fields = ['status', 'result', 'created_at']
