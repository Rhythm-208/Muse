from django.db import models
from django.contrib.auth.models import User

class Muse(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    photo1 = models.ImageField(upload_to = 'images/',blank=False)
    photo2 = models.ImageField(upload_to = 'images/',blank = False)
    Scores = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


