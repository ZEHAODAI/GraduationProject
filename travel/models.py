from django.db import models


class Spot(models.Model):
    name = models.CharField(max_length=100)
    prefecture = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    description = models.TextField()

    image = models.ImageField(
        upload_to="spots/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name