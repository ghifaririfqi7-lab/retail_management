from odoo import models, fields, api


class RetailOrder(models.Model):
    _name = 'retail.order'
    _description = 'Transaksi Retail'

    name = fields.Char('No. Order', required=True)
    customer_id = fields.Many2one(
        'retail.customer', string='Pelanggan')
    line_ids = fields.One2many(
        'retail.order.line', 'order_id',
        string='Item')
    points_earned = fields.Integer('Poin Didapat')

    @api.onchange('line_ids')
    def _onchange_line_ids(self):
        total = sum(self.line_ids.mapped('subtotal'))
        self.points_earned = int(total // 10000)

    @api.model_create_multi
    def create(self, vals_list):
        orders = super().create(vals_list)
        for order in orders:
            if order.customer_id:
                order.customer_id.points += order.points_earned
        return orders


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
    subtotal = fields.Float(
        'Subtotal', store=True, compute='_compute_subtotal')

    @api.depends('qty', 'price_unit')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.qty * line.price_unit