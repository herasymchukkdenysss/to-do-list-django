from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.decorators.http import require_POST

from to_do_list.forms import TaskForm
from to_do_list.models import Task, Tag


class TaskListView(generic.ListView):
    model = Task
    template_name = "to_do_list/task_list.html"
    context_object_name = "tasks"


class TaskCreateView(generic.CreateView):
    model = Task
    form_class = TaskForm
    template_name = "to_do_list/task_form.html"
    success_url = reverse_lazy("to_do_list:task-list")


class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "to_do_list/task_form.html"
    success_url = reverse_lazy("to_do_list:task-list")


class TaskDeleteView(generic.DeleteView):
    model = Task
    template_name = "to_do_list/task_confirm_delete.html"
    success_url = reverse_lazy("to_do_list:task-list")


@require_POST
def task_complete_undo_view(request: HttpRequest, pk: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk)

    if task.is_completed:
        task.is_completed = False
    else:
        task.is_completed = True
    task.save()

    return redirect("to_do_list:task-list")


class TagListView(generic.ListView):
    model = Tag
    template_name = "to_do_list/tag_list.html"
    context_object_name = "tags"


class TagDetailView(generic.DetailView):
    model = Tag
    template_name = "to_do_list/tag_detail.html"
    context_object_name = "tag"


class TagCreateView(generic.CreateView):
    model = Tag
    fields = ("name",)
    template_name = "to_do_list/tag_form.html"
    success_url = reverse_lazy("to_do_list:tag-list")


class TagUpdateView(generic.UpdateView):
    model = Tag
    fields = ("name",)
    template_name = "to_do_list/tag_form.html"
    success_url = reverse_lazy("to_do_list:tag-list")


class TagDeleteView(generic.DeleteView):
    model = Tag
    template_name = "to_do_list/tag_confirm_delete.html"
    success_url = reverse_lazy("to_do_list:tag-list")