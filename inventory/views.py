from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Ingredient, Waste

@api_view(['POST'])
def add_ingredient(request):
    data = request.data
    Ingredient.objects.create(
        name=data['name'],
        quantity=data['quantity'],
        expiry_date=data['expiry_date']
    )
    return Response({"message": "Ingredient added successfully"})


@api_view(['POST'])
def add_waste(request):
    data = request.data
    ingredient = Ingredient.objects.get(id=data['ingredient_id'])

    ingredient.quantity -= int(data['amount'])
    ingredient.save()

    Waste.objects.create(
        ingredient=ingredient,
        amount=data['amount'],
        reason=data['reason']
    )

    return Response({"message": "Waste recorded"})


@api_view(['GET'])
def report_summary(request):
    total_stock = sum(i.quantity for i in Ingredient.objects.all())
    total_waste = sum(w.amount for w in Waste.objects.all())

    return Response({
        "total_stock": total_stock,
        "total_waste": total_waste
    })