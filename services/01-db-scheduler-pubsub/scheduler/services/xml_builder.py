from lxml import etree


def build_order_xml(records):
    root = etree.Element("Orders")
    root.set("xmlns", "http://example.com/orders/v1")

    for record in records:
        order_el = etree.SubElement(root, "Order")
        etree.SubElement(order_el, "OrderId").text = str(record["order_id"])
        etree.SubElement(order_el, "CustomerName").text = str(record["customer_name"])
        etree.SubElement(order_el, "ProductCode").text = str(record["product_code"])
        etree.SubElement(order_el, "Quantity").text = str(record["quantity"])
        etree.SubElement(order_el, "Amount").text = str(record["amount"])
        etree.SubElement(order_el, "Status").text = str(record["status"])

    return etree.tostring(root, pretty_print=True, xml_declaration=True, encoding="UTF-8")
