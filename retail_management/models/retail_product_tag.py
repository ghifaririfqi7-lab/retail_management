from odoo import models, fields, api

class RetailTag(models.Model):
    _name = 'retail.tag'
    _description = 'Tag Produk'

    name = fields.Char('Nama Tag', required=True)


