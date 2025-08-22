from rest_framework import generics
from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer
from rest_framework.permissions import IsAuthenticated

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
from django.shortcuts import render, redirect
from .models import Product, Order, OrderItem

def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'inventory/product_list.html', {'products': products})

def order_view(request):
    products = Product.objects.all()
    message = ''
    if request.method == 'POST':
        product_id = request.POST['product']
        quantity = int(request.POST['quantity'])
        product = Product.objects.get(id=product_id)
        if product.stock >= quantity:
            order = Order.objects.create()
            OrderItem.objects.create(order=order, product=product, quantity=quantity)
            product.stock -= quantity
            product.save()
            message = 'Order placed successfully!'
        else:
            message = 'Insufficient stock.'
    return render(request, 'inventory/order_page.html', {'products': products, 'message': message})

