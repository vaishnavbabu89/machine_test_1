from rest_framework import serializers
from .models import Food,Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"

class FoodSerializer(serializers.ModelSerializer):
    category=CategorySerializer()
    class Meta:
        model=Food
        fields="__all__"

    def create(self,validated_data):
        category_data=validated_data.pop("category")
        category=Category.objects.create(**category_data)
        food=Food.objects.create(Category=category,**validated_data)
        return food
    