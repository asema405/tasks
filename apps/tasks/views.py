from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import FileTask
from .serializers import FileTaskSerializer
from .tasks import process_file_task

class FileTaskViewSet(viewsets.ModelViewSet):
    queryset = FileTask.objects.all()
    serializer_class = FileTaskSerializer

    def perform_create(self, serializer):
        task = serializer.save()
        process_file_task.delay(task.id)

    @action(detail=True, methods=['post'])
    def retry(self, request, pk=None):
        task = self.get_object()
        task.status = 'pending'
        task.save()
        process_file_task.delay(task.id)
        return Response({'status': 'task queued for retry'})