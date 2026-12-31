from django.db import models

class category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    whats_included = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(60, blank=True)
    image = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

class service(models.Model):
    category = models.ForeignKey(category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    whats_included = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(60, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
