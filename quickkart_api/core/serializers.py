from rest_framework import serializers
from .models import DeliveryAgent, DeliveryOrder

class DeliveryAgentSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryAgent
        fields = '__all__'

class DeliveryOrderSerializer(serializers.ModelSerializer):
    agent = DeliveryAgentSerializer(read_only=True)
    agent_id = serializers.PrimaryKeyRelatedField(queryset=DeliveryAgent.objects.all(), source='agent', write_only=True, required=False, allow_null=True)
    class Meta:
        model = DeliveryOrder
        fields = ['id','sender','recipient','pickup_address','delivery_address','weight_kg','delivery_type','status','tracking_code','agent','agent_id','created_at','updated_at']
        read_only_fields = ['created_at','updated_at']
