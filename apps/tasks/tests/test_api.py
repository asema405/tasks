import pytest
from rest_framework.test import APIClient
from apps.tasks.models import FileTask
from django.core.files.uploadedfile import SimpleUploadedFile


@pytest.mark.django_db
def test_create_task():
    client = APIClient()
    file_content = b"hello world"
    file = SimpleUploadedFile("test.txt", file_content)

    response = client.post('/api/tasks/', {'file': file}, format='multipart')

    assert response.status_code == 201
    assert FileTask.objects.count() == 1
    assert FileTask.objects.first().status == 'completed'