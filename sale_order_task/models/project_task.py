# -*- coding: utf-8 -*-
"""""task  model"""
from odoo import  models,fields,api
class ProjectTask(models.Model):
    _inherit = 'project.task'
    sale_order_id_id=fields.Many2one('sale.order')
    product_id=fields.Many2one('product.product')