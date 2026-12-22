from odoo import fields, models

class DistVendor(models.Model):
    _name = 'dist.vendor'
    _description = 'Dist Vendor'

    name = fields.Char('No. Vendor', required=True)