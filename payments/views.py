from django.shortcuts import render, get_object_or_404
from orders.models import Order
from django.http import HttpRequest, HttpResponse


def payment_process(request: HttpRequest, order_id:int) -> HttpResponse:
    template_name1 = 'payments/confirmation.html'
    template_name2 = 'payments/process.html'

    order = get_object_or_404(Order, id=order_id)
    
    if request.POST:
        order.paid = True
        order.save()
        
        return render(request, template_name1,{'order':order})
    return render(request, template_name2, {'order':order})

