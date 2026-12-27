from odoo import api, fields, models

class RetailDiscount(models.Model):
    _name = 'retail.discount'
    _description = 'Pengaturan Discount'

    name = fields.Char(name='Nama Diskon',required=True)
    description=fields.Char(string='Description Diskon')
    percent=fields.Float(name='Persentase (%)')