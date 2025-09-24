from rest_framework import serializers
from .models import Order,OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
   class Meta:
          
        model = OrderItem
        fields = "__all__"


class OrderSerializer(serializers.ModelSerializer):
    orderItem = serializers.SerializerMethodField(method_name="get_order_item",read_only=True)
    class Meta:
        model = Order
        fields = "__all__"


    def get_order_item(self,obj):
        orderitem = obj.orderitem.all()
        serializer = OrderItemSerializer(orderitem , many=True)
        return serializer.data