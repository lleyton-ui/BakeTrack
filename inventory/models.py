from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    expiry_date = models.DateField()

    def __str__(self):
        return self.name


class Waste(models.Model):
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    amount = models.IntegerField()
    reason = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)