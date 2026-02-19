from django.db import models
from django.conf import settings


class Category(models.Model):
    title = models.CharField("Название", max_length=100)
    slug = models.SlugField("Slug", unique=True)

    def __str__(self):
        return self.title


class Tour(models.Model):
    title = models.CharField("Название", max_length=200)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)

    country = models.CharField("Страна", max_length=100)
    city = models.CharField("Город", max_length=100)
    duration = models.PositiveIntegerField("Длительность (дней)")

    image = models.ImageField("Фото", upload_to="tours/")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="tours")

    is_active = models.BooleanField("В наличии", default=True)
    created_at = models.DateTimeField("Добавлено", auto_now_add=True)

    def __str__(self):
        return self.title
    
class Order(models.Model):
    STATUS_CART = "cart"
    STATUS_NEW = "new"
    STATUS_CONFIRMED = "confirmed"
    STATUS_CANCELED = "canceled"

    STATUS_CHOICES = [
        (STATUS_CART, "Корзина"),
        (STATUS_NEW, "Новый"),
        (STATUS_CONFIRMED, "Подтвержден"),
        (STATUS_CANCELED, "Отменен"),
    ]



    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    cancel_reason = models.TextField("Причина отказа", blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_CART)

    def total(self):
        return sum(i.total() for i in self.items.all())

    def __str__(self):
        return f"Заказ #{self.id} ({self.get_status_display()})"

    def items_count(self):
        return sum(i.quantity for i in self.items.all())

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total(self):
        return self.tour.price * self.quantity
