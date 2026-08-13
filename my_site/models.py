from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    description=models.TextField()
    price = models.DecimalField(decimal_places=2, max_digits=8, blank=False, null=False)

    class Meta:
        managed = True
        db_table = 'items'