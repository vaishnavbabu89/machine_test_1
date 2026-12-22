from django.shortcuts import render
from .models import Category,Food
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import CategorySerializer,FoodSerializer
# Create your views here.
""" registering the menu"""
@api_view(["POST"])
def register(request):
    obj=FoodSerializer(data=request.data)
    if obj.is_valid():
        obj.save()
        return Response(obj.data)
    return Response(obj.errors)

"""view all"""
@api_view(["GET"])
def all(request):
    data=Food.objects.all()
    obj=FoodSerializer(data,many=True)
    return Response(obj.data)

""" delete the item"""
@api_view(["DELETE"])
def item_delete(request,id):
    data=Food.objects.get(id=id)
    data.delete()
    return Response("deleted")