from odoo import api, fields, models
from odoo.exceptions import UserError


class RetailOrder(models.Model):
    _inherit = 'retail.order'

def action_confirm(self):
    for order in self:
        if order.subtotal>order.customer_id.retail_credit_limit:
            raise UserError("tidak boleh Melebihi batas limit customer")
    super().action_confirm()