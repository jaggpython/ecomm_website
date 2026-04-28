from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from .models import Category, Product, CartItem
from .serializers import CategorySerializer, SignupSerializer, ProductSerializer, CartSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from .pagination import ProductPagination
from rest_framework.permissions import IsAuthenticated

# 🔐 SIGNUP
@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created successfully"},
                        status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 🔑 LOGIN
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {"error": "Username and password required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)

    if user:
        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "username": user.username
        }, status=status.HTTP_200_OK)

    return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    parser_classes = [MultiPartParser, FormParser]



class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all().order_by('-id')
    serializer_class = ProductSerializer
    parser_classes = [MultiPartParser, FormParser]
    pagination_class = ProductPagination  # ✅ attach here

    def get_queryset(self):
        queryset = Product.objects.all().order_by('-id')

        # 🔍 Filter by category
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)

        return queryset
    

# 🛒 Get Cart
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_cart(request):
    items = CartItem.objects.filter(user=request.user)
    serializer = CartSerializer(items, many=True)

    return Response(serializer.data, status=status.HTTP_200_OK)


# ➕ Add to Cart
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_to_cart(request):
    serializer = CartSerializer(data=request.data)

    if serializer.is_valid():
        product = serializer.validated_data['product']

        item, created = CartItem.objects.get_or_create(
            user=request.user,
            product=product
        )

        if not created:
            item.quantity += 1
            item.save()

        return Response({"message": "Added to cart"}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 🔄 Update Quantity
@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def update_cart(request, pk):
    try:
        item = CartItem.objects.get(id=pk, user=request.user)
    except CartItem.DoesNotExist:
        return Response({"error": "Item not found"}, status=404)

    quantity = request.data.get("quantity")

    if quantity is not None:
        item.quantity = quantity
        item.save()

    return Response({"message": "Updated"}, status=200)


# ❌ Remove Item
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def remove_from_cart(request, pk):
    try:
        item = CartItem.objects.get(id=pk, user=request.user)
        item.delete()
        return Response({"message": "Removed"}, status=204)
    except CartItem.DoesNotExist:
        return Response({"error": "Item not found"}, status=404)
