from rest_framework import serializers
from .models import Food,Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"

