# -*- coding: utf-8 -*-
"""
Purchase Order"""
from odoo import fields, models
class PurchaseOrder(models.Model):
    """ Purchase Order """
    _inherit = ['mail.activity.mixin','mail.thread','purchase.order']
    _description = 'Purchase Order'

    def _cron_create_activity(self):
        """ Cron to create activity  for delayed purchase order """
        for order in (self.search([('state', '=', 'purchase')]).
                filtered(lambda l: l.receipt_status != 'full')):
            for picks in order.picking_ids:
                if picks.date_deadline:
                    if (picks.date_deadline).date() < fields.Date.today():
                        users = (self.env.ref("purchase.group_purchase_manager")
                                 .user_ids)
                        for user in users:
                            if not (self.env['mail.activity'].
                                    search_count([('po_id', '=', order.id),
                                                  ('user_id', '=', user.id)])):
                                order.activity_schedule(
                                    activity_type_id=self.env.ref
                                    ('activity_delay_po.delay_po_activity').id,
                                    summary='please check and validate the '
                                            'reception of ' + f" -{order.name} ",
                                    user_id=user.id,
                                    po_id=order.id,
                                )
