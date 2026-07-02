CREATE OR REPLACE FUNCTION sp_process_pending_orders()
RETURNS TABLE(order_id VARCHAR, status VARCHAR, message TEXT) AS $$
BEGIN
    UPDATE processed_orders po
    SET status = 'COMPLETED'
        FROM (
            SELECT id, order_id AS oid
            FROM processed_orders
            WHERE status = 'PENDING'
            LIMIT 100
        ) pending
    WHERE po.id = pending.id;

    RETURN QUERY
    SELECT po.order_id::VARCHAR, po.status::VARCHAR, 'Processed by stored procedure'::TEXT
    FROM processed_orders po
    WHERE po.status = 'COMPLETED'
      AND po.processed_at >= NOW() - INTERVAL '1 minute';
END;
$$ LANGUAGE plpgsql;
