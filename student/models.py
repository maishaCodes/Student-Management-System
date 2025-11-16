from django.db import models
from authentications.models import UserProfile
from administration.models import Course
# Create your models here.

class StudentProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='admin_profile'
    )
    
    roll_no = models.CharField(max_length=6)
    course = models.ForeignKey(Course, on_delete=models.RESTRICT, blank=True, null=True)


    def __str__(self):
        return self.user.email if self.user else "No User"

