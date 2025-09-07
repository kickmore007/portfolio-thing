from django.urls import path

from .views import start_order
from . import views
 
urlpatterns = [
    path('start_order/', start_order, name='start_order'),
    path('cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),
]
