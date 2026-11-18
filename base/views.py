
from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def task_view(request):
    search_query = request.GET.get('search', '')

    tasks = Task.objects.filter(user=request.user)

    if search_query:
        tasks = tasks.filter(title__icontains=search_query)

    return render(request, 'base/tasks.html', {
        'task_list': tasks,
        'search_query':search_query,
    })


@login_required
def specific_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    return render(request, 'base/task-detail.html', {
        'task': task
    })


@login_required
def create_task_view(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, "Task created successfully!")

            return redirect('task')

    else:
        form = TaskForm()

    return render(request, 'base/add-task.html', {
        'form': form
    })


@login_required
def delete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        task.delete()
        messages.success(request, "Task Deleted Successfully!")

        return redirect('task')

    return render(request, 'base/delete-task.html', {
        'task': task
    })


@login_required
def edit_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, "Task Updated Successfully!")

            return redirect('task')

    else:
        form = TaskForm(instance=task)

    return render(request, 'base/add-task.html', {
        'form': form
    })
