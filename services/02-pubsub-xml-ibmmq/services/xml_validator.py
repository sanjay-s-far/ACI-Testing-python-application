import logging

from lxml import etree

logger = logging.getLogger(__name__)


def validate_order_xml(xml_bytes: bytes) -> bool:
    try:
        root = etree.fromstring(xml_bytes)
        if root.tag != "Orders" and not root.tag.endswith("Orders"):
            logger.warning("Unexpected root element: %s", root.tag)
            return False
        return True
    except etree.XMLSyntaxError as exc:
        logger.error("Invalid XML: %s", exc)
        return False
