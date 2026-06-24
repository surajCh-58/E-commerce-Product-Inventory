from django.urls import path
from . import views
urlpatterns = [
    path('insert',views.InsertEdit,name="insert"),
    path('edit/<int:pk>',views.InsertEdit,name="edit"),
    path('delete/<int:pk>',views.DeleteRecord,name="delete"),
    path('allproduct',views.AllProduct,name="allproducts")
]
