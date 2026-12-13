from rest_framework import serializers
from .models import Product, Order, OrderItem, Article




class ArticleListCreateSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(read_only=True, source='owner.username')
    
    class Meta:
        model = Article
        fields = ('id', 'name', 'owner', 'owner_name', 'is_active', 'created_at', 'updated_at',)
        
    
    def get_owner_name(self, obj):
        if obj.owner:
            return obj.owner.username