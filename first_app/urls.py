from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

from rest_framework.routers import DefaultRouter
from django.urls import path, include
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet)  
router.register(r'reviews', views.ReviewViewSet)  

urlpatterns = [
    path ('', include(router.urls))

    # path('', views.Product_list_createview.as_view()),
    # path('<int:pk>/', views.Product_DetailViews.as_view()),

    # path('reviews/', views.ReviewCreateView.as_view()),
    # path('reviews/<int:pk>/', views.ReviewDetailView.as_view()),
]
