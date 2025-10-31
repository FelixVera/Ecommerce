from decimal import Decimal
from typing import Iterator, Dict, Any
from store.models import Product
from django.http import HttpRequest



class Cart:
    def __init__(self,request: HttpRequest) -> None:
        """
        Initialize the cart from the user session.
        """
        self.session = request.session
        cart = self.session.get('cart')
        
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart
    
    def add(self, product: Product, quantity: int=1) -> None:
        """
        Add a product to your cart or increase its quantity.
        """
        
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {'quantity':0
                                     ,'price':str(product.price)}
        self.cart[product_id]['quantity'] += quantity
        self.save()
    
    def save(self) -> None:
        """
        Mark the session as modified so that Django saves it.        """
        self.session.modified = True
        
    
    def remove(self, product: Product) -> None:
        """
        Remove a product from the cart. 
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()
    
    
    def clear(self) -> None:
        """
        Empty the entire cart.
        """
        self.session['cart'] = {}
        self.save()
        
    def __iter__(self) -> Iterator[Dict[str, Any]]:
        """
        Iterate over the products in the cart, adding the Product instance and total_price.
        """
        
        product_ids = self.cart.keys()
        products= Product.objects.filter(id__in=product_ids)
        for product in products:
            item = self.cart[str(product.id)]
            item['product'] = product
            item['total_price'] = Decimal(item['price']) * item['quantity']
            yield item
    
    def get_total_price(self) -> Decimal:
        """
        Return the total price of the cart.
        """
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())