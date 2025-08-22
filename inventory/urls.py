from django.urls import path
from .views import (
    ProductListCreateView,
    OrderListCreateView,
    product_list_view,
    order_view,
)

urlpatterns = [
    # ✅ API Endpoints
    path('api/products/', ProductListCreateView.as_view(), name='api-products'),
    path('api/orders/', OrderListCreateView.as_view(), name='api-orders'),

    # ✅ Frontend HTML Pages
    path('product-list/', product_list_view, name='product-list'),
    path('place-order/', order_view, name='place-order'),
]
