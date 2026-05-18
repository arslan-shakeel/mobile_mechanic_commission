from odoo import models, fields

class AccountMove(models.Model):
    _inherit = 'account.move'

    mechanic_id = fields.Many2one('mobile.mechanic')

    def action_create_mechanic_commission(self):

        self.env['mechanic.commission'].create({
            'mechanic_id': self.mechanic_id.id,
            'invoice_id': self.id,
            'repair_amount': self.amount_total,
        })

    def action_post(self):

        res = super().action_post()

        for rec in self:

            if rec.mechanic_id:

                self.env['mechanic.commission'].create({
                    'mechanic_id': rec.mechanic_id.id,
                    'invoice_id': rec.id,
                    'repair_amount': rec.amount_total,
                    'state': 'confirmed'
                })

        return res
