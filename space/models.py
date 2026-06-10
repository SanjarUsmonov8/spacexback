from django.db import models
# Create your models here.
class Mahsulot(models.Model):
 # All parts must accept text/strings to match your JSON data
    part1 = models.CharField(max_length=255, blank=True, null=True)
    part2 = models.CharField(max_length=255, blank=True, null=True)
    part3 = models.CharField(max_length=255, blank=True, null=True)
    
    # Using TextField for parts 4-6 since descriptions can be long
    part4 = models.TextField(blank=True, null=True)
    part5 = models.TextField(blank=True, null=True)
    part6 = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name