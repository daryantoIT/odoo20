import string
from odoo import models, fields,api
from odoo.exceptions import ValidationError

class RetailOrder(models.Model):
    _name = 'retail.order'
    _inherit = ['mail.thread']
    _description = 'Transaksi Retail'

    name = fields.Char('No. Order', required=True,tracking=True)
    customer_id = fields.Many2one(
        'retail.customer', string='Pelanggan')
    line_ids = fields.One2many(
        'retail.order.line', 'order_id',
        string='Item')

    points_earned = fields.Integer('Poin Didapat')

    @api.onchange('line_ids.subtotal')
    def _onchange_line_ids(self):
        total = sum(self.line_ids.mapped('subtotal'))
        self.points_earned = int(total // 10000)

    points_earned_compute = fields.Float(compute='_compute_points',string='Point (compute)',store=True)

    @api.depends('line_ids')
    def _compute_points(self):
        for rec in self:
            rec.points_earned_compute = sum(rec.line_ids.mapped('subtotal')) // 10000

    state = fields.Selection([('new', 'New'), ('confirmed', 'Confirmed')],
                              string='Status',default='new',required=True,index=True)

    def action_confirm(self):
        self.state = 'confirmed'
        # if time.hour>15:
        #     raise ValidationError("Tidak boleh validasi lebih dari jam 3 sore")

    def action_reset(self):
        self.state = 'new'

    subtotal = fields.Float(string='Subtotal',compute='_compute_subtotal', store=True)

    @api.depends('line_ids.subtotal')
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = sum(rec.line_ids.mapped('subtotal'))

class RetailOrderLine(models.Model):
    _name = 'retail.order.line'
    _description = 'Item Transaksi'

    order_id = fields.Many2one(
        'retail.order', string='Transaksi',
        required=True, ondelete='cascade')
    product_id = fields.Many2one(
        'retail.product', string='Produk')
    qty = fields.Integer('Jumlah', default=1)
    price_unit = fields.Float('Harga Satuan')

    subtotal = fields.Float('Subtotal',compute='_compute_subtotal', store=True)

    @api.onchange('product_id')
    def _onchange_product(self):
        if self.product_id:
            self.price_unit = self.product_id.price

    @api.depends('qty', 'price_unit')
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = rec.qty * rec.price_unit

    @api.constrains('price_unit')
    def _check_price(self):
        for rec in self:
            if rec.price_unit < 0:
                raise ValidationError(
                    'Harga tidak boleh negatif.')

    @api.constrains('qty')
    def _check_qty(self):
        for rec in self:
            if rec.qty < 0:
                rec.unlink()
                raise ValidationError(
                    'Qty tidak boleh negatif.')
