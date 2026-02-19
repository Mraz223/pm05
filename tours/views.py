from django.shortcuts import render, get_object_or_404
from .models import Tour, Category
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth import authenticate
from .models import Order, OrderItem
from django.shortcuts import redirect


def catalog(request):
    tours = Tour.objects.filter(is_active=True)

    sort = request.GET.get('sort', '')

    if sort == 'duration':
        tours = tours.order_by('-duration')  
    elif sort == 'title':
        tours = tours.order_by('title')     
    elif sort == 'price':
        tours = tours.order_by('price')   
        tours = tours.order_by('-created_at')  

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

@login_required
def add_to_cart(request, pk):
    tour = get_object_or_404(Tour, pk=pk)

    order, _ = Order.objects.get_or_create(user=request.user, is_confirmed=False)

    item, created = OrderItem.objects.get_or_create(order=order, tour=tour)

    if not created:
        item.quantity += 1
        item.save()

    return redirect('tours:cart')

@login_required
def cart(request):
    order = Order.objects.filter(user=request.user, is_confirmed=False).first()
    return render(request, "tours/cart.html", {"order": order})


@login_required
def change_qty(request, item_id, delta):
    item = get_object_or_404(OrderItem, id=item_id)

    item.quantity += delta
    if item.quantity <= 0:
        item.delete()
    else:
        item.save()

    return redirect("tours:cart")


@login_required
def confirm_order(request):
    order = Order.objects.filter(user=request.user, is_confirmed=False).first()

    password = request.POST.get("password")
    user = authenticate(username=request.user.username, password=password)

    if not user:
        return JsonResponse({"error": "Неверный пароль"})

    order.is_confirmed = True
    order.save()

    return JsonResponse({"success": True})



@login_required
def qty_inc(request, item_id):
    item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__is_confirmed=False)
    item.quantity += 1
    item.save()
    return redirect("tours:cart")


@login_required
def qty_dec(request, item_id):
    item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__is_confirmed=False)
    item.quantity -= 1
    if item.quantity <= 0:
        item.delete()
    else:
        item.save()
    return redirect("tours:cart")