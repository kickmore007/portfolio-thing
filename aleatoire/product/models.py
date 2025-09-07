from django.contrib.auth.models import User
from django.db import models
from django.core.files import File

from io import BytesIO
from PIL import Image

class Category(models.Model):
    """
    Product category model for organising products into groups.
    Uses slug for SEO-friendly URLs.
    """
    name = models.CharField(max_length=255)
    slug = models.SlugField()

    class Meta:
        ordering = ('name',) #ordered by name by default

    def __str__(self):
        return self.name
    
class Product(models.Model):
    """
    Main product model containing all product information.
    Handles stock management, pricing, images, and ratings.
    """
    
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)

    #basic product info
    name = models.CharField(max_length=255)
    slug = models.SlugField()
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    #image handling
    image = models.ImageField(upload_to='uploads/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='uploads/', blank=True, null=True)
    
    #inventory management
    stock = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ('-created_at',) #ordered by latest products

    @property
    def is_in_stock(self): #checks if in stock
        return self.stock > 0
    
    def reduce_stock(self, quantity=1): #reduce stock when item is purchased
        if self.stock >= quantity:
            self.stock -= quantity
            self.save()
    
    def __str__(self):
        return self.name
    
    def get_display_price(self):
        return round(self.price / 100) #converts price from cents to dollars for display
    
    def get_thumbnail(self):
        if self.thumbnail:
            return self.thumbnail.url
        else:
            if self.image:
                self.thumbnail = self.make_thumbnail(self.image) #autogenerate thumbnail from image
                self.save()

                return self.thumbnail.url
            else:
                return 'https://via.placeholder.com/240x240x.jpg'
    
    def make_thumbnail(self, image, size=(300, 300)):
        img = Image.open(image)
        img = img.convert('RGB')
        img.thumbnail(size)

        thumb_io = BytesIO()
        img.save(thumb_io, 'JPEG', quality=85)

        thumbnail = File(thumb_io, name=image.name)

        return thumbnail

    def get_rating(self):
        reviews_total = 0

        for review in self.reviews.all(): 
            reviews_total += review.rating

        if reviews_total > 0: #average rating
            return reviews_total / self.reviews.count()

        return 0


class Review(models.Model): 
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    rating = models.IntegerField(default=3)
    content = models.TextField()
    created_by = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)