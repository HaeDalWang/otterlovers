from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Aquarium, Review, ReviewHelpful
from .serializers import (AquariumSerializer, AquariumDetailSerializer, 
                         ReviewSerializer, ReviewCreateSerializer)

class AquariumListCreateView(generics.ListCreateAPIView):
    queryset = Aquarium.objects.all()
    serializer_class = AquariumSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        location = self.request.query_params.get('location')
        has_otters = self.request.query_params.get('has_otters')
        search = self.request.query_params.get('search')

        if location:
            queryset = queryset.filter(location__icontains=location)
        if has_otters is not None:
            queryset = queryset.filter(has_otters=has_otters.lower() == 'true')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | 
                Q(description__icontains=search) |
                Q(otter_species__icontains=search)
            )

        return queryset.order_by('-created_at')

class AquariumDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Aquarium.objects.all()
    serializer_class = AquariumDetailSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class AquariumReviewsView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        aquarium_id = self.kwargs['aquarium_id']
        return Review.objects.filter(aquarium_id=aquarium_id)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ReviewCreateSerializer
        return ReviewSerializer

    def perform_create(self, serializer):
        aquarium_id = self.kwargs['aquarium_id']
        aquarium = get_object_or_404(Aquarium, id=aquarium_id)
        
        # 이미 리뷰를 작성했는지 확인
        if Review.objects.filter(author=self.request.user, aquarium=aquarium).exists():
            raise serializers.ValidationError("이미 이 수족관에 대한 리뷰를 작성하셨습니다.")
        
        serializer.save(author=self.request.user, aquarium=aquarium)

class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_helpful(request, review_id):
    review = get_object_or_404(Review, id=review_id)
    helpful, created = ReviewHelpful.objects.get_or_create(user=request.user, review=review)
    
    if not created:
        helpful.delete()
        review.helpful_count -= 1
        is_helpful = False
    else:
        review.helpful_count += 1
        is_helpful = True
    
    review.save(update_fields=['helpful_count'])
    return Response({'is_helpful': is_helpful, 'helpful_count': review.helpful_count})

class UserReviewsView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(author=self.request.user)