from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import TaskForm
from .models import Task


def create_task_with_form(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)  # Наполняем форму данными из запроса
        if form.is_valid():
            form.save()  # Автоматически создает запись в базе данных!
            return redirect('task_list_form')  # Перенаправляем на список задач
    else:
        form = TaskForm()  # Создаем пустую форму для GET-запроса

    # Для демонстрации также передадим список всех задач, чтобы видеть результат
    tasks = Task.objects.all().order_by('-created_at')

    return render(request, 'core/task_form.html', {'form': form, 'tasks': tasks})