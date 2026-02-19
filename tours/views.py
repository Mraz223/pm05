from django.shortcuts import render, get_object_or_404
from .models import Tour, Category


def catalog(request):
    tours = Tour.objects.filter(is_active=True)

    # сортировка
    sort = request.GET.get('sort', '')

    if sort == 'duration':
        tours = tours.order_by('-duration')  # по длительности (от больших)
    elif sort == 'title':
        tours = tours.order_by('title')      # по названию
    elif sort == 'price':
        tours = tours.order_by('price')      # по цене
    else:
        tours = tours.order_by('-created_at')  

    # фильтр по категории
    category = request.GET.get('category', '')
    if category:
        tours = tours.filter(category__slug=category)

    categories = Category.objects.all()

    return render(request, 'tours/catalog.html', {
        'tours': tours,
        'categories': categories,
        'selected_sort': sort,
        'selected_category': category,
    })


def tour_detail(request, pk):
    tour = get_object_or_404(Tour, pk=pk, is_active=True)
    return render(request, 'tours/tour_detail.html', {'tour': tour})
