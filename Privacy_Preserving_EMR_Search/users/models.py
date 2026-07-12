from django.db import models

class User(models.Model):
    ROLE_CHOICES = [
        ('doctor', 'Doctor'),
        ('nurse', 'Nurse'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.email


class Patient(models.Model):
    name = models.CharField(max_length=100)
    problem = models.TextField()
    assigned_doctor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name


class EMR(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    encrypted_data = models.TextField()
    keywords_hash = models.TextField()
    embedding = models.TextField()


# 🔥 NEW: SEARCH LOG
class SearchLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    query = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)