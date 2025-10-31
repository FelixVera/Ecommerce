from django.shortcuts import render, redirect, get_object_or_404
from store.models import Product
from django.http import HttpResponse, HttpRequest
from .cart import Cart  

def add_to_cart(request: HttpRequest, product_id: int) -> HttpResponse:
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product, quantity=1)
    return redirect('cart:cart_detail')



def cart_detail(request: HttpRequest) -> HttpResponse:
    template_name = 'cart/detail.html'
    cart = Cart(request)
    return render(request,template_name , {'cart': cart})


def cart_remove(request:HttpRequest , product_id: int) -> HttpResponse:
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart:cart_detail')
