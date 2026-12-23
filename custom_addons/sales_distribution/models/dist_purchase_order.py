from odoo import api, fields, models

class DistPurchaseOrder(models.Model):
    _name = 'dist.purchase.order'
    _description = 'Sales Distribution'

    name = fields.Char('No. Order', required=True)
    vendor_id = fields.Many2one(
        'dist.vendor', string='Vendor')
    line_ids = fields.One2many(
        'dist.purchase.order.line', 'purchase_order_id',
        string='Item')

    state = fields.Selection([('new', 'New'), ('confirmed', 'Confirmed')],
                             string='Status', default='new', required=True, index=True)

    def action_confirm(self):
        self.state = 'confirmed'

    def action_reset(self):
        self.state = 'new'


class DistPurchaseOrderLine(models.Model):
    _name = 'dist.purchase.order.line'
    _description = 'Item Transaksi'

    purchase_order_id = fields.Many2one(
        'dist.purchase.order', string='Purchase Order',
        required=True, ondelete='cascade')
    product_id = fields.Many2one(
        'dist.product', string='Produk')
    qty = fields.Integer('Jumlah', default=1)
    price_unit = fields.Float('Harga Satuan')

    subtotal = fields.Float('Subtotal',compute='_compute_subtotal', store=True)

    @api.depends('qty', 'price_unit')
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = rec.qty * rec.price_unit
