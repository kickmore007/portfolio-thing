from django.conf import settings

from product.models import Product

class Cart(object):
    """
    Shopping cart class that manages cart data in user sessions.
    Handles adding/removing products, calculating totals, and persisting cart state.
    """
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)

        if not cart: #create empty cart if none exists
            cart = self.session.get(settings.CART_SESSION_ID, {})

        self.cart = cart

    def __iter__(self):
        for p in self.cart.keys():
            self.cart[str(p)]['product'] = Product.objects.get(pk=p)

        for item in self.cart.values():
            item['total_price'] = int(item['product'].price * item['quantity']) / 100

            yield item
    
    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())
    

    def save(self):
        """
        Persist cart changes to user session.
        Marks session as modified to ensure data is saved.
        """
        self.session [settings. CART_SESSION_ID] = self.cart
        self.session.modified = True
    
    def add(self, product_id, quantity=1, update_quantity=False): 
        product_id = str(product_id)

        if product_id not in self.cart:
            self.cart[product_id] = {'quantity': 0, 'id': product_id}  # Start at 0

        if update_quantity:
            self.cart[product_id]['quantity'] += int(quantity) #can be positive or negative (-/+)

            if self.cart[product_id]['quantity'] <= 0: #remove item if drops to 0 or below
                self.remove(product_id)
        else:
            # simply add to existing quantity
            self.cart[product_id]['quantity'] += int(quantity)
        
        self.save()
    
    def remove(self, product_id):  #completely remove product from cart
        if product_id in self.cart: 
            del self.cart[product_id] 
            self.save()

    def get_total_cost(self): #calculate total cart value 
        for p in self.cart.keys():
            self.cart[str(p)]['product'] = Product.objects.get(pk=p)

        return sum(item['product'].price * item['quantity'] / 100 for item in self.cart.values()) #multiplies by quantities
    
    def get_item(self, product_id):
        if str(product_id) in self.cart:
            return self.cart[str(product_id)]
        else:
            return None
        
    def clear(self):
        self.cart = {}
        self.save()