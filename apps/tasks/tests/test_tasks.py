import pytest
from apps.tasks.models import FileTask
from apps.tasks.services import process_file_content
from django.core.files.uploadedfile import SimpleUploadedFile


@pytest.mark.django_db
def test_service_logic():
    content = "line1\nline2\nword"
    task = FileTask.objects.create(file=SimpleUploadedFile("test.txt", content.encode()))
    result = process_file_content(task.file.path)

    assert result['lines'] == 3
    assert result['words'] == 3
    assert result['characters'] > 0