import logging

from lxml import etree

logger = logging.getLogger(__name__)


def parse_orders_xml(xml_bytes: bytes) -> list[dict]:
    root = etree.fromstring(xml_bytes)
    orders = []

    for order_el in root.iter():
        if not order_el.tag.endswith("Order") or order_el is root:
            continue
        order = {
            "order_id": _text(order_el, "OrderId"),
            "customer_name": _text(order_el, "CustomerName"),
            "product_code": _text(order_el, "ProductCode"),
            "quantity": int(_text(order_el, "Quantity") or "0"),
            "amount": float(_text(order_el, "Amount") or "0"),
            "status": _text(order_el, "Status") or "RECEIVED",
        }
        orders.append(order)

    logger.info("Parsed %d order(s) from XML", len(orders))
    return orders


def _text(parent, tag):
    for child in parent:
        if child.tag.endswith(tag):
            return child.text if child.text else ""
    return ""
