from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class NetworkNode(models.Model):
    """Модель звена сети"""

    FACTORY = "factory"
    RETAIL = "retail"
    ENTREPRENEUR = "entrepreneur"

    NODE_TYPES = [
        ("factory", "Завод"),
        ("retail", "Розничная сеть"),
        ("entrepreneur", "Индивидуальный предприниматель"),
    ]

    node_type = models.CharField(max_length=20, choices=NODE_TYPES, verbose_name="Тип звена сети")
    name = models.CharField(max_length=255, verbose_name="Название")
    supplier = models.ForeignKey("self", on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Поставщик")
    debt = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Задолженность перед поставщиком",
        default=0,
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")

    class Meta:
        verbose_name = "Звено сети по продаже электроники"
        verbose_name_plural = "Звенья сети по продаже электроники"

    def get_level(self):
        """Определяет уровень в иерархии"""
        if self.supplier is None:
            return 0
        return self.supplier.get_level() + 1

    def get_admin_url(self):
        """Универсальный метод для получения URL админки"""
        # Все звенья сети используют одну и ту же модель
        return reverse("admin:sales_networknode_change", args=[self.id])

    def clean(self):
        # Проверка, что поставщик не является самим собой
        if self.supplier and self.supplier.id == self.id:
            raise ValidationError({"supplier": "Нельзя указывать себя в качестве поставщика."})

        # Дополнительная проверка: завод не должен иметь поставщика
        if self.node_type == self.FACTORY and self.supplier:
            raise ValidationError({"supplier": "Завод не может иметь поставщика."})

    @property
    def display_type(self):
        """Свойство для отображения типа звена"""
        return dict(self.NODE_TYPES).get(self.node_type, "Неизвестно")

    def __str__(self):
        return f"{self.name} ({self.display_type})"


class Product(models.Model):
    """Модель продукта"""

    name = models.CharField(max_length=255, verbose_name="Название")
    model = models.CharField(max_length=255, null=True, blank=True, verbose_name="Модель")
    release_date = models.DateField(verbose_name="Дата выхода на рынок")

    # Продукт может принадлежать любому звену сети
    network_node = models.ForeignKey(
        "sales.NetworkNode", on_delete=models.CASCADE, related_name="products", verbose_name="Звено сети"
    )

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

    def __str__(self):
        return self.name


class Contact(models.Model):
    """Модель Контакта"""

    email = models.EmailField(verbose_name="Email")
    country = models.CharField(max_length=100, verbose_name="Страна")
    city = models.CharField(max_length=100, verbose_name="Город")
    street = models.CharField(max_length=255, verbose_name="Улица")
    house_number = models.CharField(max_length=20, verbose_name="Номер дома")

    network_node = models.ForeignKey(
        "sales.NetworkNode", on_delete=models.CASCADE, related_name="contacts", verbose_name="Звено сети"
    )

    class Meta:
        verbose_name = "Контакт"
        verbose_name_plural = "Контакты"

    def __str__(self):
        return self.email
