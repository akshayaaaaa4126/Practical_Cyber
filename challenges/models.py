from django.db import models
from django.conf import settings  # Import settings to use AUTH_USER_MODEL

from django.db import models
from django.conf import settings  

# challenges/models.py
from django.db import models

class Challenge(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    points = models.IntegerField()
    category = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='Easy')
    file = models.FileField(upload_to='challenge_files/', blank=True, null=True) 
    solution = models.TextField(blank=True, null=True)  # Optional: Store the solution # Add this field

    def __str__(self):
        return self.title


from django.db import models
from django.conf import settings

from django.conf import settings

class Submission(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE)
    submitted_at = models.DateTimeField(auto_now_add=True)
    solution = models.TextField()
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title}"
    def save(self, *args, **kwargs):
        # If the submission is correct, update the user's score
        if self.is_correct and not self.pk:  # Only on creation
            self.user.score += self.challenge.points
            self.user.save()
        super().save(*args, **kwargs)