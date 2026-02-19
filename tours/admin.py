from django.contrib import admin
from .models import Category, Tour
from .models import Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ('title', 'slug')


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('title', 'country', 'city', 'duration', 'price', 'is_active', 'created_at')
    list_filter = ('is_active', 'country', 'category')
    search_fields = ('title', 'country', 'city')



admin.site.register(Order)
admin.site.register(OrderItem)
