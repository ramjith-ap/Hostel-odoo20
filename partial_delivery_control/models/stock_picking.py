# -*- coding: utf-8 -*-
"""model for stock picking"""

from ast import literal_eval
from odoo import api, fields, models

class StockPicking(models.Model):
    """class for stock picking"""

    _inherit = 'stock.picking'

    state = fields.Selection([
        ('draft', 'Draft'),
        ('waiting', 'Waiting Another Operation'),
        ('confirmed', 'Waiting'),
        ('assigned', 'Ready'),
        ('to_review', 'To review'),
        ('done', 'Done'),
        ('cancel', 'Cancelled'),
    ], string='Status', compute='_compute_state',
        copy=False, index=True, readonly=True, store=True, tracking=True,
        help=" * Draft: The transfer is not confirmed yet. Reservation "
             "doesn't apply.\n"
             " * Waiting another operation: This transfer is waiting for"
             " another operation before being ready.\n"
             " * Waiting: The transfer is waiting for the availability of "
             "some products.\n(a) The shipping policy is \""
             "As soon as possible\": no product could be reserved.\n(b) "
             "The shipping policy is \"When all products are ready\": "
             "not all the products could be reserved.\n"
             " * Ready: The transfer is ready to be processed.\n(a) "
             "The shipping policy is \"As soon as possible\": at"
             " least one product has been reserved.\n(b) The shipping policy is"
             " \"When all products are ready\": all product have been reserved.\n"
             " * Done: The transfer has been processed.\n"
             " * Cancelled: The transfer has been cancelled.")
    is_approver = fields.Boolean(compute='_compute_is_approver',
                                 string='Approver',default=False)

    def button_validate(self):
        """validate button function"""
        if self.partner_id:
            if (self.env.context.get('skip_backorder')==True or
                    self.partner_id.is_vip==True):
                return super().button_validate()
            else:
                no_partial_delivery_allowed=(self.move_ids.product_id.
                             product_tmpl_id.filtered(lambda m
                             : m.allow_partial_delivery == False)).ids
                partial_delivery=(self.move_ids.filtered(lambda m
                         : m.product_uom_qty != m.quantity).product_tmpl_id).ids
                if any(x in no_partial_delivery_allowed for x in partial_delivery):
                    self.state = 'to_review'
                else:
                    return super().button_validate()
        else:
            no_partial_delivery_allowed = (
                self.move_ids.product_id.product_tmpl_id.filtered(
                    lambda m: m.allow_partial_delivery
                              == False)).ids
            partial_delivery = (self.move_ids.filtered(
                lambda m: m.product_uom_qty !=
                          m.quantity).product_tmpl_id).ids
            if any(x in no_partial_delivery_allowed for x in partial_delivery):
                self.state = 'to_review'
            else:
                return super().button_validate()
    @api.depends()
    def _compute_is_approver(self):
        """method to compute is_approver or not"""
        param = self.env['ir.config_parameter'].sudo().get_str(
            'stock_settings.user_id')
        users = self.env['res.users'].browse(literal_eval(param))
        if self.env.uid in users.ids:
            self.is_approver = True
        else:
            self.is_approver = False

    def action_approve(self):
        """action to approve the partial delivery request"""
        return super().button_validate()
