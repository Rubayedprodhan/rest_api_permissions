from rest_framework import serializers
from . models import Product, Review

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

          
class ReviewSerializer(serializers.ModelSerializer):
   #review = ProductSerializer(many=True, read_only = True)
    reviewer = serializers.StringRelatedField()

    class Meta:
        model = Review
        fields = '__all__'
