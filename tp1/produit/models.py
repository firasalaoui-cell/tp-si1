from django.db import models
from django.utils import timezone

class Category(models.Model):
    cat_name = models.CharField(max_length=100)

    def __str__(self):
        return self.cat_name


class Ingredient(models.Model):
    ing_name = models.CharField(max_length=100)

    def __str__(self):
        return self.ing_name


class Product(models.Model):
    prd_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 related_name="products")
    ingredients = models.ManyToManyField(Ingredient, related_name="products")

    def __str__(self):
        return self.prd_name
  




class Commande(models.Model):
    Description_cmd = models.CharField(max_length=50)
    Date_cmd = models.DateField(default=timezone.now) 
    Produit_cmd = models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return self.Description_cmd