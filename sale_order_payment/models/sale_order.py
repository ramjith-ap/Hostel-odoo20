# -*- coding: utf-8 -*-
""" Sale Order Payment Model """
from odoo import api, fields, models
class SaleOrderPayment(models.Model):
    _inherit = 'sale.order'

    def action_pay_button(self):
        for record in self:
            inv=record.invoice_ids
        action_register_payment = inv.action_register_payment()
        wizard = self.env[action_register_payment['res_model']].with_context(
            action_register_payment['context']).create({})
        wizard.action_create_payments()
        print(wizard)
        print(wizard.line_ids)
        print('end')
        print(inv.invoice_line_ids)
        print(inv.line_ids)
        print(inv.transaction_ids)








        # for record in self:
        #     inv=record.invoice_ids.id
        #     print(inv)
        #     self.env['account.payment.register'].action_create_payments(inv)
        #     print(record.invoice_ids.state)






