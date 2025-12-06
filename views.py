from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer
from .permissions import HybridPermission
from rest_framework.permissions import IsAuthenticated

class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, HybridPermission]
