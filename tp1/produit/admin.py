from django.contrib import admin
from .models import Category, Ingredient, Product, Commande

admin.site.register(Category)
admin.site.register(Ingredient)
admin.site.register(Product)
admin.site.register(Commande)