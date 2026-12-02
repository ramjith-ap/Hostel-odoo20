# -*- coding: utf-8 -*-
""" Sale Order Payment Model """
from odoo import  fields, models
class SaleOrderPayment(models.Model):
    """ Class to represent a sale order payment """
    _inherit = 'sale.order'
    payment_count=fields.Integer(string='Payment Count',
                                 compute='_compute_payment_count')

    def action_pay_button(self):
        """method to pay the sale order"""
        for record in self:
            inv=record.invoice_ids
            wizard = self.env['account.payment.register'].with_context(
                active_model='account.move',
                active_ids=inv.ids,).create({})
            wizard.action_create_payments()

    def action_payments_stat_button(self):
        """method to show the payments """
        for record in self:
            return {
                'type': 'ir.actions.act_window',
                'name': 'Payments',
                'res_model': 'account.payment',
                'view_mode': 'list,form',
                'domain': [('id', 'in',
                            record.invoice_ids.reconciled_payment_ids.ids)]
            }

    def _compute_payment_count(self):
        """method to calculate the number of payments"""
        for record in self:
            payments=record.invoice_ids.reconciled_payment_ids
            record.payment_count=len(payments)
