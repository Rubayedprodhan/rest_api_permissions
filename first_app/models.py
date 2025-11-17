
from django.db import models
from django.contrib.auth.models import User
class Product(models.Model):

    title = models.CharField(max_length=100)
    description = models.TextField()
    images = models.ImageField(upload_to='Image/', null=True, blank=True)
    price = models.FloatField()
    in_stock = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE,  related_name='reviews')
    reviewer = models.CharField(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.reviewer}, {self.rating}"
    
