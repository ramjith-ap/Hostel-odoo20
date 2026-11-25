
from odoo import fields, models, api
class AccountPayment(models.Model):
    _inherit = 'account.payment'

    @api.model_create_multi

    def action_post(self):
        """Method to give default sequencing for payments created"""
        res=super().action_post()
        self.name=(self.env['ir.sequence']
                             .next_by_code('account_payment'))
        print(self.name)
        return res