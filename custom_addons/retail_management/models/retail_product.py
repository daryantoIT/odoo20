from odoo import models, fields

class RetailProduct(models.Model):
    _name = "retail.product"
    _description = "Retail Product"

    #Sudah otomatis ditambahkan oleh odoo
    # id = fields.Integer("ID", auto_increment=True, readonly=True,required=True)
    name = fields.Char(string="Name", required=True)
    price = fields.Float(string="Price")

    code = fields.Char(string="Code")
# tambahkan di class RetailProduct
    tag_ids = fields.Many2many(
        'retail.tag', string='Tag')