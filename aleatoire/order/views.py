from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.context_processors import cart
from cart.cart import Cart
from .models import Order, OrderItem

def start_order(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        address_line_1 = request.POST.get('address_line_1')
        address_line_2 = request.POST.get('address_line_2')
        country = request.POST.get('country')
        city = request.POST.get('city')
        state = request.POST.get('state')
        zipcode = request.POST.get('zipcode')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        order = Order.objects.create(user=request.user, first_name=first_name, last_name=last_name, address_line_1=address_line_1, address_line_2=address_line_2, country=country, state=state, city=city, zipcode=zipcode, email=email, phone=phone)

        cart_data = cart(request)
        actual_cart = cart_data['cart']
  
        for item in actual_cart:
            product = item['product']
            quantity = int(item['quantity'])
            price = product.price * quantity

            item = OrderItem.objects.create(order=order, product=product, price=price, quantity=quantity)

        cart_instance = Cart(request)
        cart_instance.clear()
        
        messages.success(request, f'Your order #{order.id} has been created successfully!')
        
        return redirect('myaccount')

    return redirect('cart')

@login_required
def cancel_order(request, order_id):  
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    if order.cancel_order():
        messages.success(request, f'Order #{order.id} has been cancelled.')
    else:
        messages.error(request, 'This order cannot be cancelled (already shipped).')
    
    return redirect('myaccount')