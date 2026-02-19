from django.db import models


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
