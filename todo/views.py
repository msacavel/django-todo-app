from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

def index(request):
    todos = Todo.objects.all().order_by('resolved', 'due_date')
    return render(request, 'index.html', {'todos': todos})

def create(request):
    if request.method == 'POST':
        Todo.objects.create(
            title=request.POST['title'],
            due_date=request.POST.get('due_date') or None
        )
        return redirect('/')
    return render(request, 'create.html')

def edit(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.title = request.POST['title']
        todo.due_date = request.POST.get('due_date') or None
        todo.save()
        return redirect('/')
    return render(request, 'edit.html', {'todo': todo})

def delete(request, todo_id):
    get_object_or_404(Todo, id=todo_id).delete()
    return redirect('/')

def resolve(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.resolved = True
    todo.save()
    return redirect('/')
