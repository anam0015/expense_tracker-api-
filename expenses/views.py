from django.shortcuts import render

from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Expense
from .serializers import ExpenseSerializer


# GET all expenses
@api_view(['GET'])
def expenses_view(request):
    expenses = Expense.objects.all()
    serializer = ExpenseSerializer(expenses, many=True)
    return Response(serializer.data)


# POST (single + multiple insert)
@api_view(['POST'])
def insert_expense(request):
    many = isinstance(request.data, list)   # check list or single object
    serializer = ExpenseSerializer(data=request.data, many=many)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# PUT (update expense)
@api_view(['PUT'])
def update_expense(request, pk):
    expense = get_object_or_404(Expense, id=pk)
    serializer = ExpenseSerializer(expense, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#DELETE (delete expense)
@api_view(['DELETE'])
def delete_expense(request, pk):
    expense = get_object_or_404(Expense, id=pk)
    expense.delete()
    return Response({"message": "Expense deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

#patch view
@api_view(['PATCH'])
def patch_expense(request, pk):
    expense = get_object_or_404(Expense, id=pk)

    serializer = ExpenseSerializer(
        expense,
        data=request.data,
        partial=True   # ✅ this makes it PATCH (partial update)
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)

    return Response(serializer.errors, status=400)