# -*- coding: utf-8 -*-
"""stock picking"""
from odoo import models
class StockPicking(models.Model):
    """Stock picking class"""
    _inherit = 'stock.picking'
    def button_validate(self):
        """ validate stock picking  with completion of activity """
        res=super().button_validate()
        activity_type=self.env.ref('activity_delay_po.delay_po_activity')
        for order in self.purchase_id:
            if order.receipt_status =='full':
                (order.activity_ids.filtered
                 (lambda r: r.activity_type_id==activity_type)
                 .action_done())
        return res
