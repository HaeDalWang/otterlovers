from rest_framework import serializers
from .models import Category, Product, ProductImage, Favorite, Message, Transaction
from apps.users.serializers import UserSerializer

class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'product_count', 'created_at']

    def get_product_count(self, obj):
        return obj.products.filter(status='available').count()

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_primary', 'created_at']

class ProductSerializer(serializers.ModelSerializer):
    seller = UserSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    product_images = ProductImageSerializer(many=True, read_only=True)
    is_favorited = serializers.SerializerMethodField()
    tags_list = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'seller', 'title', 'description', 'category', 'price', 
                 'condition', 'status', 'location', 'shipping_available', 
                 'shipping_cost', 'images', 'tags', 'tags_list', 'views_count', 
                 'favorites_count', 'is_favorited', 'product_images', 
                 'created_at', 'updated_at']
        read_only_fields = ['id', 'views_count', 'favorites_count', 'created_at', 'updated_at']

    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, product=obj).exists()
        return False

    def get_tags_list(self, obj):
        if obj.tags:
            return [tag.strip() for tag in obj.tags.split(',')]
        return []

class ProductCreateSerializer(serializers.ModelSerializer):
    category_id = serializers.IntegerField()

    class Meta:
        model = Product
        fields = ['title', 'description', 'category_id', 'price', 'condition', 
                 'location', 'shipping_available', 'shipping_cost', 'images', 'tags']

    def create(self, validated_data):
        validated_data['seller'] = self.context['request'].user
        return super().create(validated_data)

class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)
    receiver = UserSerializer(read_only=True)
    product = ProductSerializer(read_only=True)

    class Meta:
        model = Message
        fields = ['id', 'sender', 'receiver', 'product', 'content', 'is_read', 'created_at']
        read_only_fields = ['id', 'created_at']

class MessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['content']

    def create(self, validated_data):
        validated_data['sender'] = self.context['request'].user
        validated_data['receiver_id'] = self.context['receiver_id']
        validated_data['product_id'] = self.context['product_id']
        return super().create(validated_data)

class TransactionSerializer(serializers.ModelSerializer):
    buyer = UserSerializer(read_only=True)
    seller = UserSerializer(read_only=True)
    product = ProductSerializer(read_only=True)

    class Meta:
        model = Transaction
        fields = ['id', 'buyer', 'seller', 'product', 'price', 'status', 
                 'meeting_location', 'meeting_time', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class TransactionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['price', 'meeting_location', 'meeting_time', 'notes']

    def create(self, validated_data):
        validated_data['buyer'] = self.context['request'].user
        validated_data['seller_id'] = self.context['seller_id']
        validated_data['product_id'] = self.context['product_id']
        return super().create(validated_data)