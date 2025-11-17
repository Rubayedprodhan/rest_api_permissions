from rest_framework import viewsets
from .models import Product, Review
from .Serializers import ProductSerializer, ReviewSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from . import permissions


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.prefetch_related('reviews')
    serializer_class = ProductSerializer
@permission_classes([IsAuthenticated])
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related('product')
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsviewerOrReadOnly,IsAuthenticated]




#@api_view(['GET', 'POST'])

#list all product create a new movie
# class Product_list_createview(generics.ListCreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

# #update/delete

# class Product_DetailViews(generics.RetrieveDestroyAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
     


# class ReviewCreateView(generics.ListCreateAPIView):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializer 

# class ReviewDetailView(generics.RetrieveDestroyAPIView):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializer 





# def product_list(request):
#     if request.method == 'GET':
#         product = models.Product.objects.all()
#         serializer= ProductSerializer(product, many = True)
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         serializer = ProductSerializer(data= request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status = status.HTTP_201_CREATED )
#         return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
        

# @api_view(['GET','PUT','PATCH', 'DELETE'])

# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     if request.method == 'GET':
#         serializer = ProductSerializer(product)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     elif request.method == 'PUT':
#         serializer = ProductSerializer(product, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)


#     elif request.method == 'PATCH':
#         serializer = ProductSerializer(product, data=request.data, partaial =True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
           
#     elif request.method == 'DELETE':
#         serializer.delete()
#         return Response({'messages' : 'Product Delete Successfully'})







# def product_list(request):
#     product = models.Product.objects.all()
#     serializer= ProductSerializer(product, many=True)
#     return Response(serializer.data)




















# @api_view(['GET', 'POST'])
# def product_list(request):
#     if request.method == 'GET':
#         products = Product.objects.all()
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)
    
#     elif request.method == 'POST':
#         serializer = ProductSerializer(data=request.data)  # POST body data
#         if serializer.is_valid():
#             serializer.save()  # database এ save
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# # --------- GET single product / PUT update / DELETE product ---------
# @api_view(['GET', 'PUT', 'DELETE'])
# def product_detail(request, pk):
#     try:
#         product = Product.objects.get(pk=pk)
#     except Product.DoesNotExist:
#         return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

#     if request.method == 'GET':
#         serializer = ProductSerializer(product)
#         return Response(serializer.data)

#     elif request.method == 'PUT':
#         serializer = ProductSerializer(product, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     elif request.method == 'DELETE':
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
