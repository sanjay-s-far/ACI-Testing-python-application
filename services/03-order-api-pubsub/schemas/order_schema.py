from marshmallow import Schema, fields, validate


class OrderItemSchema(Schema):
    product_code = fields.Str(required=True, validate=validate.Length(min=1, max=64))
    quantity = fields.Int(required=True, validate=validate.Range(min=1))
    unit_price = fields.Decimal(required=True, as_string=True)


class OrderSchema(Schema):
    order_id = fields.Str(required=True, validate=validate.Length(min=1, max=64))
    customer_id = fields.Str(required=True, validate=validate.Length(min=1, max=64))
    customer_name = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    items = fields.List(fields.Nested(OrderItemSchema), required=True, validate=validate.Length(min=1))
    currency = fields.Str(load_default="USD", validate=validate.Length(equal=3))
    notes = fields.Str(load_default="")
