from odoo import models, fields

class MechanicCommission(models.Model):
    _name = 'mechanic.commission'
    _description = 'Mechanic Commission'

    name = fields.Char(default='New')

    mechanic_id = fields.Many2one('mobile.mechanic')
    invoice_id = fields.Many2one('account.move')

    repair_amount = fields.Float()
    mechanic_commission = fields.Float()
    shop_commission = fields.Float()

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed')
    ], default='draft')
