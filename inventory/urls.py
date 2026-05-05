from django.urls import path
from . import views

urlpatterns = [
    path('ingredients/add/', views.add_ingredient),
    path('waste/add/', views.add_waste),
    path('reports/summary/', views.report_summary),
]