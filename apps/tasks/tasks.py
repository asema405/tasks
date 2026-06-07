from celery import shared_task
from .models import FileTask
from .services import process_file_content


@shared_task(bind=True)
def process_file_task(self, task_id):
    try:
        task = FileTask.objects.get(id=task_id)
        task.status = 'processing'
        task.save()

        result = process_file_content(task.file.path)
        task.result = result
        task.status = 'completed'
    except Exception as e:
        task.status = 'failed'
        task.error_message = str(e)

    task.save()