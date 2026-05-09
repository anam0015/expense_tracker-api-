from django.urls import path
from .views import *


urlpatterns = [
    path('expenses/',expenses_view,name='expenses'),
    path('create/', insert_expense,name='create'),
    path('update/<int:pk>/', update_expense,name='update'),
    path('delete/<int:pk>/', delete_expense,name='delete'),
    path('patch/<int:pk>/',patch_expense,name="patch")


]

     
