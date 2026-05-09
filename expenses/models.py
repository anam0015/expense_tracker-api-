from django.db import models


# Create your models here.

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Food'),
        ('travel', 'Travel'),
        ('bills', 'Bills'),
        ('shopping', 'Shopping'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    amount = models.FloatField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    date = models.DateField(auto_now_add=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title