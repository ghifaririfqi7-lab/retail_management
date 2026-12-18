from odoo import models, fields, api
from odoo.exceptions import ValidationError


class RetailProduct(models.Model):
    _name = "retail.product"
    _description = "Retail Product"

    name = fields.Char(string="Name", required=True)
    price = fields.Float(string="Price")
    code = fields.Char(string="Code")
    tag_ids = fields.Many2many('retail.tag', string='Tag')

    @api.constrains('price')
    def _check_price(self):
        for rec in self:
            if rec.price < 0:
                raise ValidationError('Harga tidak boleh negatif.')