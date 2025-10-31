from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from .models import Order, OrderItem
from cart.cart import Cart 



def order_create(request: HttpRequest) -> HttpResponse:
    template_name = 'orders/create.html'
    cart = Cart(request)
    if request.POST:
        order = Order.objects.create()
        for item in cart:
            OrderItem.objects.create(
                order=order
                ,Product=item['product']
                ,price=item['price']
                ,quantity= item['quantity']
            )
        cart.clear()  
        return redirect('payments:payments_process', order_id= order.id)
    return render(request, template_name, {'cart':cart})

