from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest

from to_do_list.models import Task, Tag


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "content",
        "display_tags",
        "created_at",
        "deadline",
        "is_completed",
    )

    def get_queryset(self, request: HttpRequest) -> QuerySet:
        queryset = super().get_queryset(request)
        return queryset.prefetch_related("tags")

    @admin.display(description="Tags")
    def display_tags(self, obj: Task) -> str:
        return "; ".join(tag.name for tag in obj.tags.all())


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        "name",
    )
