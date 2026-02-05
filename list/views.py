
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Todo


# ---------------- SIGNUP ----------------
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'list/signup.html',
                {'error': 'Username already exists'}
            )

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'list/signup.html')


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user is not None:
            login(request, user)
            return redirect('todo_list')
        else:
            return render(
                request,
                'list/login.html',
                {'error': 'Invalid username or password'}
            )

    return render(request, 'list/login.html')


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- TODO LIST ----------------
@login_required
def todo_list(request):
    if request.method == 'POST':
        Todo.objects.create(
            user=request.user,
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            deadline=request.POST.get('deadline')
        )
        return redirect('todo_list')

    todos = Todo.objects.filter(user=request.user)
    return render(request, 'list/todo.html', {'todos': todos})


# ---------------- COMPLETE TASK ----------------
@login_required
def complete_task(request, id):
    task = get_object_or_404(Todo, id=id, user=request.user)
    task.completed = True
    task.save()
    return redirect('todo_list')


# ---------------- EDIT TASK ----------------
@login_required
def edit_task(request, id):
    task = get_object_or_404(Todo, id=id, user=request.user)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.deadline = request.POST.get('deadline')
        task.save()
        return redirect('todo_list')

    return render(request, 'list/edit.html', {'task': task})


# ---------------- DELETE TASK ----------------
@login_required
def delete_task(request, id):
    task = get_object_or_404(Todo, id=id, user=request.user)
    task.delete()
    return redirect('todo_list')


# ---------------- TASK DETAILS ----------------
@login_required
def task_details(request, id):
    task = get_object_or_404(Todo, id=id, user=request.user)
    return render(request, 'list/details.html', {'task': task})
