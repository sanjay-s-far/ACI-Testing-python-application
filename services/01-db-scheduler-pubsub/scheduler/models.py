from django.db import models


class OrderRecord(models.Model):
    order_id = models.CharField(max_length=64, unique=True)
    customer_name = models.CharField(max_length=255)
    product_code = models.CharField(max_length=64)
    quantity = models.IntegerField(default=1)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=32, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "order_records"

    def __str__(self):
        return self.order_id
