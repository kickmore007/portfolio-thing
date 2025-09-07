from django.shortcuts import render, get_object_or_404, redirect

from .models import Product, Review

def product(request, slug):
    """
    Display individual product details and handle review submissions.)
    """
    product = get_object_or_404(Product, slug=slug)

    if request.method == 'POST':
        rating = request.POST.get('rating', 3) #default rating
        content = request.POST.get('content', '')

        if content:
            reviews = Review.objects.filter(created_by=request.user, product=product)

            if reviews.count() > 0: # Updates existing review instead of creating duplicate
                review = reviews.first()
                review.rating = rating
                review.content = content
                review.save()
            else:
                review = Review.objects.create( # Create new review for this user and product
                    product=product,
                    rating=rating,
                    content=content,
                    created_by=request.user
                )

            return redirect('product', slug=slug)
        
    
    return render(request, 'product/product.html', {'product': product})
