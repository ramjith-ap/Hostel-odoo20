# -*- coding: utf-8 -*-
"""stock picking"""
from odoo import fields, models, api
class StockPicking(models.Model):
    _inherit = 'stock.picking'
    def button_validate(self):
        super().button_validate()
        print(self.purchase_id.activity_ids)