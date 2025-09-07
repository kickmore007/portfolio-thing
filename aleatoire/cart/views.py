from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

from cart.context_processors import cart

from .cart import Cart
from order.models import Order, OrderItem
from .forms import ShippingCountryForm
from product.models import Product

DEFAULT_COUNTRY_CODE = 'AU' # Australia default

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if not product.is_in_stock:
        # Return error response for HTMX
        response = render(request, 'cart/menu_cart.html')
        response['HX-Trigger'] = 'stock-error'
        return response
    
    cart = Cart(request)
    cart.add(product_id)
    
    # REDUCE STOCK WHEN ADDING TO CART
    product.reduce_stock(1)

    return render(request, 'cart/menu_cart.html')

def cart(request): #regular cart view
    return render(request, 'cart/cart.html')

def update_cart(request, product_id, action):
    product = get_object_or_404(Product, pk=product_id)
    cart = Cart(request)

    if action == 'increment':
        if not product.is_in_stock:
            # Return current state without changes
            cart_item = cart.get_item(product_id)
            if cart_item:
                quantity = cart_item['quantity']
                item = {
                    'product': {
                        'id': product.id,
                        'name': product.name,
                        'image': product.image,
                        'get_thumbnail': product.get_thumbnail(),
                        'price': product.price,
                    },
                    'total_price': (quantity * product.price) / 100,
                    'quantity': quantity,
                }
            else:
                item = None
            
            response = render(request, 'cart/partials/cart_item.html', {'item': item})
            response['HX-Trigger'] = 'stock-error'
            return response
        
        cart.add(product_id, 1, True) #add 1 more to cart
        product.reduce_stock(1)

    elif action == 'decrement':
        cart_item = cart.get_item(product_id)
        if cart_item and cart_item['quantity'] > 0:
            cart.add(product_id, -1, True)
            # INCREASE STOCK BACK WHEN DECREMENTING
            product.stock += 1
            product.save()
            
    elif action == 'remove':
        cart_item = cart.get_item(product_id)
        if cart_item:
            current_quantity = cart_item['quantity']
            cart.add(product_id, -current_quantity, True)
            # RETURN ALL STOCK WHEN REMOVING FROM CART
            product.stock += current_quantity
            product.save()

    # reload item to get fresh state
    product = Product.objects.get(pk=product_id)
    cart_item = cart.get_item(product_id)

    if cart_item:
        quantity = cart_item['quantity']

        item = {
            'product': {
                'id': product.id,
                'name': product.name,
                'image': product.image,
                'get_thumbnail': product.get_thumbnail(),
                'price': product.price,

            },
            'total_price': (quantity * product.price) / 100,
            'quantity': quantity,

        }
    else:
        item = None

    response = render(request, 'cart/partials/cart_item.html', {'item': item})
    response['HX-Trigger'] = 'update-menu-cart'


    return response

from django_countries import countries

@login_required
def checkout(request):
    shipping_country_form = ShippingCountryForm(initial={'country': DEFAULT_COUNTRY_CODE})   # pre-fill shipping country with AU by default

    return render(request, 'cart/checkout.html', {
        'shipping_country_form': shipping_country_form, # Pass the form instance to the template
    })


def hx_menu_cart(request):
    return render(request, 'cart/menu_cart.html')    

def hx_cart_total(request):
    return render(request, 'cart/partials/cart_total.html')