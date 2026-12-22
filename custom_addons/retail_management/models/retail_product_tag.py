from odoo import api, fields, models


class RetailTag(models.Model):
    _name = 'retail.tag'
    _description = 'Tag Produk'

    name = fields.Char('Nama Tag', required=True)


