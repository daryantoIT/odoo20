from odoo import fields, models
class RetailCustomer(models.Model):
    _name = 'retail.customer'
    _description = 'Retail Customer'

    name = fields.Char('No. Customer', required=True)