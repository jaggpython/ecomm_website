from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, ProductViewSet
from .views import signup, login, get_cart, add_to_cart, update_cart, remove_from_cart

# Router for ViewSets
router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    # 🔐 Auth APIs
    path('auth/signup/', signup, name='signup'),
    path('auth/login/', login, name='login'),

    path('cart/', get_cart),
    path('cart/add/', add_to_cart),
    path('cart/<int:pk>/', update_cart),
    path('cart/<int:pk>/delete/', remove_from_cart),

    # 🛍️ API Routes
    path('', include(router.urls)),
]