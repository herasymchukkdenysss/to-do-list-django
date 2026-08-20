from django.db import models
from django.urls import reverse
from django.utils.text import Truncator


class Tag(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse("to_do_list:tag-detail", kwargs={"pk": self.pk})

    class Meta:
        ordering = ["name"]


class Task(models.Model):
    content = models.CharField(max_length=512)
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    tags = models.ManyToManyField(
        to=Tag,
        related_name="tasks",
        blank=True
    )

    def __str__(self) -> str:
        return Truncator(self.content).chars(20) + f"[Completed: {self.is_completed}]"

    def get_absolute_url(self) -> str:
        return reverse("to_do_list:task-detail", kwargs={"pk": self.pk})

    class Meta:
        ordering = [
            "is_completed",
            models.F("deadline").asc(nulls_last=True),
            "created_at",
        ]

