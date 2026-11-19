# -*- coding: utf-8 -*-

"""module hostel_account_model"""
from odoo import fields, models
class HostelAccounts(models.Model):
    """model to extend account_move and add new fields and overwrite method inside it"""
    _inherit = 'account.move'

    room_id =fields.Many2one(comodel_name='hostel.room',)

    def action_post(self):
        """method to define new action_post method"""
        for record in self:
            if record.room_id:
                res= super().action_post()
                template = self.env.ref(
                    'hostel_management.mail_template_invoice_posted')
                template.send_mail(self.    id)
                return res
            else:
                return super().action_post()
