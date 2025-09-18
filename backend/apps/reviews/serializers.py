from rest_framework import serializers
from .models import Aquarium, Review, ReviewHelpful, ReviewImage
from apps.users.serializers import UserSerializer

class ReviewImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewImage
        fields = ['id', 'image', 'caption', 'created_at']

class AquariumSerializer(serializers.ModelSerializer):
    average_rating = serializers.ReadOnlyField()
    review_count = serializers.ReadOnlyField()

    class Meta:
        model = Aquarium
        fields = ['id', 'name', 'location', 'address', 'website', 'phone', 
                 'description', 'has_otters', 'otter_species', 'admission_fee', 
                 'opening_hours', 'image', 'latitude', 'longitude', 
                 'average_rating', 'review_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class ReviewSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    aquarium = AquariumSerializer(read_only=True)
    review_images = ReviewImageSerializer(many=True, read_only=True)
    is_helpful = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = ['id', 'author', 'aquarium', 'title', 'content', 'rating', 
                 'visit_date', 'otter_experience_rating', 'crowd_level', 
                 'recommended', 'images', 'helpful_count', 'is_helpful', 
                 'review_images', 'created_at', 'updated_at']
        read_only_fields = ['id', 'helpful_count', 'created_at', 'updated_at']

    def get_is_helpful(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return ReviewHelpful.objects.filter(user=request.user, review=obj).exists()
        return False

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['title', 'content', 'rating', 'visit_date', 'otter_experience_rating', 
                 'crowd_level', 'recommended', 'images']

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        validated_data['aquarium_id'] = self.context['aquarium_id']
        return super().create(validated_data)

class AquariumDetailSerializer(AquariumSerializer):
    recent_reviews = serializers.SerializerMethodField()

    class Meta(AquariumSerializer.Meta):
        fields = AquariumSerializer.Meta.fields + ['recent_reviews']

    def get_recent_reviews(self, obj):
        recent_reviews = obj.reviews.all()[:5]
        return ReviewSerializer(recent_reviews, many=True, context=self.context).data