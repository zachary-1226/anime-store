from django.urls import path
from . import views

urlpatterns = [
    path('', views.pagina_principal, name='pagina_principal'),
    path('Category1/', views.category1, name='category1'),
    path('producto/<int:pk>/', views.detalle_producto, name='detalle_producto'), 
    path('contacto/', views.contacto, name='contacto'), 
]
