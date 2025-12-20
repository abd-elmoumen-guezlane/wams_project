from rest_framework import serializers
from .models import Category, MenuItem


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "short_description", "is_active"]


class MenuItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(
        read_only=True
    )  # Affiche la catégorie comme objet imbriqué
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )  # Permet de créer/mettre à jour via l'ID de catégorie

    class Meta:
        model = MenuItem
        fields = [
            "id",
            "name",
            "description",
            "price",
            "ingredients",
            "category",
            "category_id",
            "is_available",
            "created_at",
            "updated_at",
        ]
