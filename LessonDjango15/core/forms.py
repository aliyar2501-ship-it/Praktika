from django import forms
from django.core.exceptions import ValidationError
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'is_done']

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_done': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'title': 'Название задачи',
            'description': 'Описание',
            'is_done': 'Выполнено',
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if len(title) < 5:
            raise ValidationError("Название задачи должно содержать минимум 5 символов!")

        forbidden_words = ['купить', 'продать', 'акция', 'спам']
        for word in forbidden_words:
            if word in title.lower():
                raise ValidationError(f"Название не должно содержать рекламные слова ({word}).")

        return title

    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data.get('title')

        if title and Task.objects.filter(title__iexact=title).exists():
            self.add_error('title', "Задача с таким названием уже существует в вашем списке!")

        return cleaned_data