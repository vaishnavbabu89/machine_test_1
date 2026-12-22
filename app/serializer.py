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

    def update(self, instance, validated_data):
        food_data=validated_data.pop("category",None)
        if food_data:
            food=instance.category
            for key,value in food_data.items():
                setattr(food,key,value)
            food.save()
        return super().update(instance, validated_data)