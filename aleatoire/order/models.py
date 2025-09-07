from itertools import product
from django.contrib.auth.models import User
from django.db import models

from product.models import Product

class Order(models.Model):
    #order statuses
    ORDERED = 'ordered'
    SHIPPED = 'shipped'  
    CANCELLED = 'cancelled'

    STATUS_CHOICES = {
        (ORDERED, 'Ordered'),
        (SHIPPED, 'Shipped'),
        (CANCELLED, 'Cancelled'), 
    }

    #checkout inputs
    user = models.ForeignKey(User, related_name='orders', blank=True, null=True, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    address_line_1 = models.CharField(max_length=255)
    address_line_2 = models.CharField(max_length=255, blank=True, null=True)
    country = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    state = models.CharField(max_length=255)
    zipcode = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)


    #order details
    created_at = models.DateTimeField(auto_now_add=True)

    paid = models.BooleanField(default=False)
    paid_amount = models.IntegerField(blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=ORDERED)

    #order ottal price
    def get_total_price(self):
        total = 0
        for item in self.items.all():
            total += item.quantity * item.product.price
        return total / 100

    def can_cancel(self): 
        return self.status == self.ORDERED


    def cancel_order(self):  
        if self.can_cancel():
            self.status = self.CANCELLED #if order is in "Ordered" status it can be cancelled from can_canel function
            self.save()
            
            for item in self.items.all():
                item.product.stock += item.quantity
                item.product.save()
            
            return True
        return False

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='items', on_delete=models.CASCADE)
    price = models.IntegerField()
    quantity = models.IntegerField(default=1)