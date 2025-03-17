from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

def todo_list(request):
    todos = Todo.objects.order_by('-created_at')
    if request.method == 'POST':
        new_todo = request.POST.get('title')
        if new_todo:
            Todo.objects.create(title=new_todo)
        return redirect('todo_list')
    return render(request, 'todo/todo_list.html', {'todos': todos})

def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.delete()
    return redirect('todo_list')

def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.completed = True
    todo.save()
    return redirect('todo_list')

