# -*- coding: utf-8 -*-
"""module accountpayment"""

from odoo import models
class AccountPayment(models.Model):
    """Class to inherit account payment"""
    _inherit = 'account.payment'

    def action_post(self):
        """Method to give default sequencing for payments created"""
        res=super().action_post()
        self.name=(self.env['ir.sequence']
                             .next_by_code('account_payment'))
        print(self.name)
        return res
