# -*- coding: utf-8 -*-
"""module account move"""
from odoo import models, fields, api
from odoo.exceptions import UserError


class AccountMove(models.Model):
    """Account move model"""
    _inherit = 'account.move'

    is_source_po=fields.Boolean(string="Source Po",default=False,compute='_compute_is_source_po')

    def action_create_po(self):
        """method to create purchase order from bill"""
        source_orders=self.line_ids.purchase_line_id.order_id
        if source_orders:
            pass
        else:
            for record in self:
                po = self.env['purchase.order'].create({
                    'partner_id': record.partner_id.id,
                    'partner_ref': record.name,
                    'date_approve': fields.Datetime.now(),
                    'user_id': self.env.user.id,
                })
            for lines in record.invoice_line_ids:
                if lines.display_type!='product':
                    po_line = self.env['purchase.order.line'].create({
                        'order_id': po.id,
                        'name': lines.name,
                        'product_qty': 0,
                        'price_subtotal': lines.price_subtotal,
                        'price_unit': 0,
                        'display_type': lines.display_type,
                    })
                    lines.purchase_line_id=po_line.id
                else:
                    if lines.product_id:
                        po_line = self.env['purchase.order.line'].create({
                            'order_id': po.id,
                            'product_id': lines.product_id.id,
                            'product_qty': lines.quantity,
                            'price_unit': lines.price_unit,
                        })
                        lines.purchase_line_id = po_line.id
                    else:
                        raise UserError("Purchase order can't be created "
                                        "with only description")

    @api.depends()
    def _compute_is_source_po(self):
        """compute is_source_po boolean field"""
        for record in self:
            if self.line_ids.purchase_line_id.order_id or self.state!='draft':
                    record.is_source_po=True
            else:
                record.is_source_po=False
