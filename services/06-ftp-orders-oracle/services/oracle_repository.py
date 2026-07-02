import logging

import oracledb

from config import Config

logger = logging.getLogger(__name__)


class OracleRepository:
    def __init__(self):
        self.config = Config()
        self._pool = None

    def _get_pool(self):
        if self._pool is None:
            self._pool = oracledb.create_pool(
                user=self.config.ORACLE_USER,
                password=self.config.ORACLE_PASSWORD,
                dsn=self.config.ORACLE_DSN,
                min=1,
                max=5,
            )
        return self._pool

    def upsert_order(self, order: dict) -> None:
        if not self.config.ORACLE_USER:
            logger.warning("ORACLE_USER not set; mock upsert for order %s", order["order_id"])
            return

        pool = self._get_pool()
        with pool.acquire() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    MERGE INTO orders o
                    USING (SELECT :order_id AS order_id FROM dual) src
                    ON (o.order_id = src.order_id)
                    WHEN MATCHED THEN
                        UPDATE SET
                            customer_name = :customer_name,
                            product_code = :product_code,
                            quantity = :quantity,
                            amount = :amount,
                            status = :status,
                            updated_at = SYSTIMESTAMP
                    WHEN NOT MATCHED THEN
                        INSERT (order_id, customer_name, product_code, quantity, amount, status, created_at, updated_at)
                        VALUES (:order_id, :customer_name, :product_code, :quantity, :amount, :status, SYSTIMESTAMP, SYSTIMESTAMP)
                    """,
                    order,
                )
            connection.commit()
        logger.info("Upserted order %s in Oracle", order["order_id"])

    def upsert_orders(self, orders: list[dict]) -> int:
        for order in orders:
            self.upsert_order(order)
        return len(orders)
