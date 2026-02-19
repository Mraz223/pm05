from django.contrib import admin
from .models import Category, Tour, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ('title', 'slug')
    search_fields = ('title', 'slug')


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('title', 'country', 'city', 'duration', 'price', 'is_active', 'created_at')
    list_filter = ('is_active', 'country', 'category')
    search_fields = ('title', 'country', 'city')
    list_editable = ('is_active',)  # публикация/скрытие


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('tour', 'quantity')


@admin.action(description="Подтвердить выбранные заказы")
def confirm_orders(modeladmin, request, queryset):
    queryset.update(status=Order.STATUS_CONFIRMED, cancel_reason="")


@admin.action(description="Отменить выбранные заказы (укажите причину в заказе)")
def cancel_orders(modeladmin, request, queryset):
    queryset.update(status=Order.STATUS_CANCELED)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("created_at", "customer_fio", "items_count", "status")
    list_filter = ("status", "created_at")
    search_fields = ("user__username", "user__email")
    actions = (confirm_orders, cancel_orders)
    inlines = (OrderItemInline,)
    readonly_fields = ("created_at",)

    fieldsets = (
        ("Информация о заказе", {
            "fields": ("user", "status", "created_at")
        }),
        ("Причина отказа (если отменён)", {
            "fields": ("cancel_reason",)
        }),
    )

    def customer_fio(self, obj):
        first = (obj.user.first_name or "").strip()
        last = (obj.user.last_name or "").strip()
        full = (last + " " + first).strip()
        return full if full else obj.user.username

    customer_fio.short_description = "ФИО заказчика"
