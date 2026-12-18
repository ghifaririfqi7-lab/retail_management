from odoo import models, fields


class RetailCustomer(models.Model):
    _name = 'retail.customer'
    _description = 'Pelanggan Retail'

    name = fields.Char('Nama', required=True)
    phone = fields.Char('Telepon')
    email = fields.Char('Email')
    address = fields.Text('Alamat')
    birth_date = fields.Date('Tanggal Lahir')
    points = fields.Integer('Poin', default=0)