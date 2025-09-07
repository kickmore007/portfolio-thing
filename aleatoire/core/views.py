from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib import messages

from product.models import Product, Category

from .forms import SignUpForm, EditAccountForm

def frontpage(request):
    products = Product.objects.all()[0:8]

    """
    Display the home page with featured products.
    """

    return render(request, 'core/frontpage.html', {'products': products})

def signup(request):
    """
    Handle user registration process.
    GET: Display signup form
    POST: Process form submission and create new user account
    """
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = SignUpForm()  # <- don't pass data here

    return render(request, 'core/signup.html', {'form': form})




def shop(request):
    """
    Display shop page with product filtering, searching, and sorting
    Handles category filtering, search queries, and product sorting options.
    """
    categories = Category.objects.all()
    products = Product.objects.all() 

    active_category = request.GET.get('category', '')

    if active_category:
        products = products.filter(category__slug=active_category) #category filters

    query = request.GET.get('query', '')

    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query)) #search queries
    
    sort = request.GET.get('sort') #sorting options
    if sort == 'name_asc':
        products = products.order_by('name')
    elif sort == 'name_desc':
        products = products.order_by('-name')
    elif sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    else:
        products = products.order_by('-created_at') 

    context = {
        'categories': categories,
        'products': products,
        'active_category': active_category,
    }

    return render(request, 'core/shop.html', context)

@login_required #only for authenticated accounts
def myaccount(request):
    return render(request, 'core/myaccount.html')

@login_required #only for authenticated accounts
def edit_myaccount(request):
    if request.method == 'POST':
        form = EditAccountForm(request.POST, instance=request.user, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been updated successfully!')
            return redirect('myaccount')
    else:
        form = EditAccountForm(instance=request.user, user=request.user)

    return render(request, 'core/edit_myaccount.html', {'form': form})