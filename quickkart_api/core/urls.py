from rest_framework import routers
from django.urls import path, include
from .views import DeliveryAgentViewSet, DeliveryOrderViewSet

router = routers.DefaultRouter()
router.register(r'agents', DeliveryAgentViewSet, basename='agent')
router.register(r'orders', DeliveryOrderViewSet, basename='order')

urlpatterns = [
    path('', include(router.urls)),
]
