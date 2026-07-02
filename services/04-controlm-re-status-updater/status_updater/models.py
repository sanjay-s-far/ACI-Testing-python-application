from django.db import models


class OrderStatus(models.Model):
    order_id = models.CharField(max_length=64, unique=True)
    status = models.CharField(max_length=32, default="RE")
    payload = models.JSONField(default=dict)
    retry_count = models.IntegerField(default=0)
    last_error = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "order_status"
        indexes = [
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"{self.order_id}:{self.status}"
