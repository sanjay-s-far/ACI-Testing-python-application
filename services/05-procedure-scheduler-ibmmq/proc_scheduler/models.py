from django.db import models


class ProcessedOrder(models.Model):
    order_id = models.CharField(max_length=64)
    status = models.CharField(max_length=32)
    message = models.TextField(blank=True, default="")
    processed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "processed_orders"

    def __str__(self):
        return f"{self.order_id}:{self.status}"
