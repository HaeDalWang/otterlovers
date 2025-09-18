from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class ConservationProject(models.Model):
    PRIORITY_CHOICES = [
        ('low', '낮음'),
        ('medium', '보통'),
        ('high', '높음'),
        ('urgent', '긴급'),
    ]
    
    STATUS_CHOICES = [
        ('planning', '계획 중'),
        ('active', '진행 중'),
        ('completed', '완료'),
        ('paused', '중단'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    funding_goal = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    current_funding = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    website_url = models.URLField(blank=True)
    contact_email = models.EmailField(blank=True)
    image = models.ImageField(upload_to='conservation/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conservation_projects')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-priority', '-created_at']

    def __str__(self):
        return self.title

    @property
    def funding_percentage(self):
        if self.funding_goal and self.funding_goal > 0:
            return min((self.current_funding / self.funding_goal) * 100, 100)
        return 0

class ConservationNews(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    source = models.CharField(max_length=200, blank=True)
    source_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='conservation/news/', blank=True, null=True)
    published_date = models.DateTimeField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_date']
        verbose_name_plural = "Conservation News"

    def __str__(self):
        return self.title

class Volunteer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(ConservationProject, on_delete=models.CASCADE, related_name='volunteers')
    message = models.TextField(blank=True)
    skills = models.CharField(max_length=500, blank=True, help_text="보유 기술이나 경험")
    availability = models.CharField(max_length=200, blank=True, help_text="참여 가능 시간")
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'project']

    def __str__(self):
        return f"{self.user.username} - {self.project.title}"