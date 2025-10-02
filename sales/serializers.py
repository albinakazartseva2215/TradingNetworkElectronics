from rest_framework import serializers

from sales.models import Contact, NetworkNode, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = "__all__"


class NetworkNodeSerializer(serializers.ModelSerializer):
    contacts = ContactSerializer(many=True, read_only=True)
    products = ProductSerializer(many=True, read_only=True)
    level = serializers.SerializerMethodField()

    class Meta:
        model = NetworkNode
        fields = ["id", "node_type", "name", "supplier", "debt", "created_at", "contacts", "products", "level"]
        read_only_fields = ["debt"]  # Запрещаем обновление через API

    def get_level(self, obj):
        """Определяет уровень в иерархии"""
        return obj.get_level()  # Используем метод модели

    def validate(self, data):
        """Общая валидация данных"""
        # Завод не может иметь поставщика
        if data.get("node_type") == NetworkNode.FACTORY and data.get("supplier"):
            raise serializers.ValidationError({"supplier": "Завод не может иметь поставщика"})

        return data
