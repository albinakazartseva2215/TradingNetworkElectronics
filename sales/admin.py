from django.contrib import admin
from django.utils.html import format_html

from sales.models import Contact, NetworkNode, Product


class ContactInline(admin.TabularInline):
    model = Contact
    extra = 1


class ProductInline(admin.TabularInline):
    model = Product
    extra = 1


class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ["name", "node_type", "supplier_link", "debt", "created_at"]
    list_filter = ["node_type", "contacts__city"]  # Фильтр по городу из связанной модели Contact
    actions = ["clear_debt"]

    inlines = [ContactInline, ProductInline]

    def supplier_link(self, obj):
        if obj.supplier:
            url = obj.supplier.get_admin_url()
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "-"

    supplier_link.short_description = "Поставщик"

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("supplier")

    @admin.action(description="Очистить задолженность перед поставщиком")
    def clear_debt(self, request, queryset):
        updated_count = queryset.update(debt=0)
        self.message_user(request, f"Задолженность очищена для {updated_count} объектов.")


admin.site.register(NetworkNode, NetworkNodeAdmin)
