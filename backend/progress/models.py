from django.db import models
from users.models import User
from courses.models import Course


class Progress(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    completed_lectures = models.IntegerField(default=0)

    total_lectures = models.IntegerField(default=0)

    progress_percentage = models.FloatField(default=0)

    def save(self, *args, **kwargs):

        if self.total_lectures > 0:

            self.progress_percentage = (
                self.completed_lectures /
                self.total_lectures
            ) * 100

        super().save(*args, **kwargs)

    def __str__(self):
        return self.student.username