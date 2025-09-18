from rest_framework import serializers
from .models import ConservationProject, ConservationNews, Volunteer
from apps.users.serializers import UserSerializer

class ConservationProjectSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)
    funding_percentage = serializers.ReadOnlyField()
    volunteer_count = serializers.SerializerMethodField()
    is_volunteering = serializers.SerializerMethodField()

    class Meta:
        model = ConservationProject
        fields = ['id', 'title', 'description', 'location', 'organization', 
                 'priority', 'status', 'start_date', 'end_date', 'funding_goal', 
                 'current_funding', 'funding_percentage', 'website_url', 
                 'contact_email', 'image', 'created_by', 'volunteer_count', 
                 'is_volunteering', 'created_at', 'updated_at']
        read_only_fields = ['id', 'current_funding', 'created_at', 'updated_at']

    def get_volunteer_count(self, obj):
        return obj.volunteers.count()

    def get_is_volunteering(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Volunteer.objects.filter(user=request.user, project=obj).exists()
        return False

class ConservationNewsSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)

    class Meta:
        model = ConservationNews
        fields = ['id', 'title', 'content', 'source', 'source_url', 'image', 
                 'published_date', 'created_by', 'created_at']
        read_only_fields = ['id', 'created_at']

class VolunteerSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    project = ConservationProjectSerializer(read_only=True)

    class Meta:
        model = Volunteer
        fields = ['id', 'user', 'project', 'message', 'skills', 'availability', 'joined_at']
        read_only_fields = ['id', 'joined_at']

class VolunteerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Volunteer
        fields = ['message', 'skills', 'availability']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        validated_data['project_id'] = self.context['project_id']
        return super().create(validated_data)