from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import Http404
import requests


def manual_pagination_view(request):
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    if response.status_code != 200:
        return render(request, 'core/posts.html', {'error': 'Не удалось загрузить данные'})

    all_posts = response.json()

    per_page = 10

    try:
        current_page = int(request.GET.get('page', 1))
        if current_page < 1:
            current_page = 1
    except ValueError:
        current_page = 1

    start_index = (current_page - 1) * per_page
    end_index = start_index + per_page

    posts_page = all_posts[start_index:end_index]

    if not posts_page and current_page > 1:
        raise Http404("Страница не найдена")

    has_previous = current_page > 1
    has_next = end_index < len(all_posts)

    context = {
        'posts': posts_page,
        'current_page': current_page,
        'next_page': current_page + 1,
        'prev_page': current_page - 1,
        'has_next': has_next,
        'has_previous': has_previous,
    }

    return render(request, 'core/posts.html', context)