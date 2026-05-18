from odoo import models, fields

class MobileMechanic(models.Model):
    _name = 'mobile.mechanic'
    _description = 'Mobile Mechanic'

    name = fields.Char(required=True)
    phone = fields.Char()
    rental_amount = fields.Float()
    payable_amount = fields.Float(readonly=True)
    receivable_amount = fields.Float(readonly=True)
    active = fields.Boolean(default=True)
