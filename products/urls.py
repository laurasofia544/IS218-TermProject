from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("products/<int:product_id>/", views.product_detail, name="product_detail"),

    path("reports/feedback/", views.feedback_report, name="feedback_report"),

    path("admin/products/new/", views.product_create, name="product_create"),
    path("admin/products/<int:product_id>/edit/", views.product_update, name="product_update"),
    path("admin/products/<int:product_id>/delete/", views.product_delete, name="product_delete"),
]
