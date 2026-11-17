
from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm


def task_view(request):
    tasks = Task.objects.all().order_by('-created_at')

    return render(request, 'base/tasks.html', {
        'task_list': tasks,
    })


def specific_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    return render(request, 'base/task-detail.html', {
        'task': task
    })


def create_task_view(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('task')

    else:
        form = TaskForm()

    return render(request, 'base/add-task.html', {
        'form': form
    })


def delete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.delete()
        return redirect('task')

    return render(request, 'base/delete-task.html', {
        'task': task
    })


def edit_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task')

    else:
        form = TaskForm(instance=task)

    return render(request, 'base/add-task.html', {
        'form': form
    })
