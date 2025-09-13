from django.db import models

# Contact Model (already present)
class Contact(models.Model):
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    desc = models.TextField(max_length=20)
    date = models.DateField()

    def __str__(self):
        return self.name

# New Order Model
class Order(models.Model):
    customer_name = models.CharField(max_length=50)
    customer_email = models.EmailField()
    food_item = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.food_item}"
