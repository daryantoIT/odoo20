from odoo import models, fields

class RetailProduct(models.Model):
    _name = "retail.product"
    _description = "Retail Product"

    #Sudah otomatis ditambahkan oleh odoo
    # id = fields.Integer("ID", auto_increment=True, readonly=True,required=True)
    name = fields.Char(string="Name", required=True)
    price = fields.Float(string="Price")
    stock = fields.Float(string="Stock")
    quantity = fields.Integer(string="Quantity")
    code = fields.Char(string="Code")

    tag_ids=fields.Many2many(
        "retail.tag",string="Tag"
    )

    cost_price = fields.Float(
        'Harga Modal',
        groups='retail_management.group_retail_manager')
    
