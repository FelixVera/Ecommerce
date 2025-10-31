from django.shortcuts import render, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Product


def product_list(request: HttpRequest) -> HttpResponse:
    template_name = 'store/product_list.html'
    products = Product.objects.all()
    return render(request,template_name , {'products': products})



def product_detail(request, id: HttpRequest) -> HttpResponse:
    template_name = 'store/product_detail.html'
    product = get_object_or_404(Product, id=id)
    return render(request, template_name, {'product': product})