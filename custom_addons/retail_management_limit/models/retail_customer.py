from odoo import api, fields, models
class RetailCustomer(models.Model):
    _inherit = 'retail.customer'

    retail_credit_limit = fields.Float(string="Batas Kredit")