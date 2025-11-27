from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import DeliveryAgent, DeliveryOrder
from .serializers import DeliveryAgentSerializer, DeliveryOrderSerializer

class DeliveryAgentViewSet(viewsets.ModelViewSet):
    queryset = DeliveryAgent.objects.all()
    serializer_class = DeliveryAgentSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name','phone','vehicle_details']

    @action(detail=True, methods=['post'])
    def assign(self, request, pk=None):
        agent = self.get_object()
        order_id = request.data.get('order_id')
        try:
            order = DeliveryOrder.objects.get(pk=order_id)
        except DeliveryOrder.DoesNotExist:
            return Response({"detail":"Order not found"}, status=status.HTTP_404_NOT_FOUND)
        order.agent = agent
        order.save()
        return Response({"detail":"Agent assigned"}, status=status.HTTP_200_OK)

class DeliveryOrderViewSet(viewsets.ModelViewSet):
    queryset = DeliveryOrder.objects.all().order_by('-created_at')
    serializer_class = DeliveryOrderSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['tracking_code','recipient','sender','status']

    @action(detail=False, methods=['get'])
    def by_tracking(self, request):
        code = request.query_params.get('code')
        if not code:
            return Response({"detail":"code query param required"}, status=status.HTTP_400_BAD_REQUEST)
        orders = self.get_queryset().filter(tracking_code=code)
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        order = self.get_object()
        status_val = request.data.get('status')
        if status_val not in dict(DeliveryOrder.STATUS_CHOICES):
            return Response({"detail":"Invalid status"}, status=status.HTTP_400_BAD_REQUEST)
        order.status = status_val
        order.save()
        return Response(self.get_serializer(order).data)
