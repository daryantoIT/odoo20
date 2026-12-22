from odoo import models, fields

class DistProduct(models.Model):
    _name = "dist.product"
    _description = "dist Product"

    name = fields.Char(string="Name", required=True)
    price = fields.Float(string="Price")