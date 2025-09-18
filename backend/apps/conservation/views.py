from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import ConservationProject, ConservationNews, Volunteer
from .serializers import (ConservationProjectSerializer, ConservationNewsSerializer, 
                         VolunteerSerializer, VolunteerCreateSerializer)

class ConservationProjectListCreateView(generics.ListCreateAPIView):
    queryset = ConservationProject.objects.all()
    serializer_class = ConservationProjectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        queryset = super().get_queryset()
        status_filter = self.request.query_params.get('status')
        priority_filter = self.request.query_params.get('priority')
        location_filter = self.request.query_params.get('location')

        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if priority_filter:
            queryset = queryset.filter(priority=priority_filter)
        if location_filter:
            queryset = queryset.filter(location__icontains=location_filter)

        return queryset

class ConservationProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ConservationProject.objects.all()
    serializer_class = ConservationProjectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ConservationNewsListCreateView(generics.ListCreateAPIView):
    queryset = ConservationNews.objects.all()
    serializer_class = ConservationNewsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class ConservationNewsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ConservationNews.objects.all()
    serializer_class = ConservationNewsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def volunteer_for_project(request, project_id):
    project = get_object_or_404(ConservationProject, id=project_id)
    
    # 이미 자원봉사 신청했는지 확인
    if Volunteer.objects.filter(user=request.user, project=project).exists():
        return Response({'error': '이미 이 프로젝트에 자원봉사 신청을 하셨습니다.'}, 
                       status=status.HTTP_400_BAD_REQUEST)
    
    serializer = VolunteerCreateSerializer(data=request.data, 
                                         context={'request': request, 'project_id': project_id})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def cancel_volunteer(request, project_id):
    project = get_object_or_404(ConservationProject, id=project_id)
    volunteer = get_object_or_404(Volunteer, user=request.user, project=project)
    volunteer.delete()
    return Response({'message': '자원봉사 신청이 취소되었습니다.'})

class ProjectVolunteersView(generics.ListAPIView):
    serializer_class = VolunteerSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        project_id = self.kwargs['project_id']
        return Volunteer.objects.filter(project_id=project_id)