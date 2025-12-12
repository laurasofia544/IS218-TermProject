from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    # Store a STATIC path like "images/p1.jpg" (keeps it beginner/simple)
    image = models.CharField(max_length=255, blank=True, default="images/placeholder.jpg")

    def __str__(self):
        return self.name


class Feedback(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="feedback")
    rating = models.PositiveSmallIntegerField() 
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} ({self.rating}/5)"
