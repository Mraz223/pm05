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
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False)

    def total(self):
        return sum(i.total() for i in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total(self):
        return self.tour.price * self.quantity
