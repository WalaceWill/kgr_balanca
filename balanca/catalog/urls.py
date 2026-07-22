from django.urls import path
from . import views

from .views import pdf_pesagem_admin


urlpatterns = [
    path('', views.index, name='index'),
    path('admin/catalog/pesagens/<int:id>/pdf/', pdf_pesagem_admin, name='pdf_pesagem_admin'),
]   