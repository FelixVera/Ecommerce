from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('store.urls', namespace='store')), 
    path('admin/', admin.site.urls),
    path('cart/', include('cart.urls', namespace='cart')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('payments/', include('payments.urls', namespace='payments')),
]
