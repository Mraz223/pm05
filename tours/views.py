from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth import authenticate
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Tour, Category, Order, OrderItem


def catalog(request):
    tours = Tour.objects.filter(is_active=True)

    sort = request.GET.get('sort', '')
    if sort == 'duration':
        tours = tours.order_by('-duration')          # по длительности
    elif sort == 'title':
        tours = tours.order_by('title')              # по названию
    elif sort == 'price':
        tours = tours.order_by('price')              # по цене
    else:
        tours = tours.order_by('-created_at')        # по новизне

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
    tour = get_object_or_404(Tour, pk=pk, is_active=True)

    # корзина хранится как заказ со статусом CART
    order, _ = Order.objects.get_or_create(
        user=request.user,
        status=Order.STATUS_CART
    )

    item, created = OrderItem.objects.get_or_create(order=order, tour=tour)
    if not created:
        item.quantity += 1
        item.save()

    return redirect('tours:cart')


@login_required
def cart(request):
    # показываем ТОЛЬКО корзину (CART)
    order = Order.objects.filter(user=request.user, status=Order.STATUS_CART).first()
    return render(request, "tours/cart.html", {"order": order})


@login_required
def qty_inc(request, item_id):
    # менять количество можно ТОЛЬКО в корзине (CART)
    item = get_object_or_404(
        OrderItem,
        id=item_id,
        order__user=request.user,
        order__status=Order.STATUS_CART
    )
    item.quantity += 1
    item.save()
    return redirect("tours:cart")


@login_required
def qty_dec(request, item_id):
    item = get_object_or_404(
        OrderItem,
        id=item_id,
        order__user=request.user,
        order__status=Order.STATUS_CART
    )
    item.quantity -= 1
    if item.quantity <= 0:
        item.delete()
    else:
        item.save()
    return redirect("tours:cart")


@login_required
@require_POST
def confirm_order(request):
    # оформляем: CART -> NEW (после проверки пароля)
    order = Order.objects.filter(user=request.user, status=Order.STATUS_CART).first()
    if not order or not order.items.exists():
        return JsonResponse({"error": "Корзина пуста"})

    password = request.POST.get("password", "")
    user = authenticate(username=request.user.username, password=password)
    if not user:
        return JsonResponse({"error": "Неверный пароль"})

    order.status = Order.STATUS_NEW
    order.save()
    return JsonResponse({"success": True})


@login_required
def profile(request):
    orders = (
        Order.objects
        .filter(user=request.user)
        .exclude(status=Order.STATUS_CART)
        .order_by('-created_at')
    )
    return render(request, "tours/profile.html", {"orders": orders})


@login_required
@require_POST
def delete_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    if order.status != Order.STATUS_NEW:
        messages.error(request, "Удалять можно только новые заказы.")
        return redirect("tours:profile")

    order.delete()
    messages.success(request, "Заказ удалён.")
    return redirect("tours:profile")
