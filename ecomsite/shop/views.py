from django.shortcuts import render
from .models import products
from django.core.paginator import Paginator
import json


def index(request):
    product_objects = products.objects.all()
    item_name = request.GET.get('item-name')
    if item_name and item_name.strip():
        product_objects = product_objects.filter(title__icontains=item_name)
    paginator = Paginator(product_objects, 4)
    page = request.GET.get('page')
    product_objects = paginator.get_page(page)
    return render(request, 'shop/index.html', {'product_objects': product_objects, 'item_name': item_name or ''})


def detail(request, id):
    product_object = products.objects.get(id=id)
    return render(request, 'shop/detail.html', {'product_object': product_object})


def cart(request):
    all_products = list(products.objects.values('id', 'title', 'price', 'image'))
    products_json = json.dumps(all_products)
    return render(request, 'shop/cart.html', {'products_json': products_json})
