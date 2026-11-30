# -*- coding: utf-8 -*-
"""module config.settings"""
from odoo import models,fields
class ConfigSettings(models.TransientModel):
    """class to define the configuration settings model"""
    _inherit = 'res.config.settings'

    product_threeshold=fields.Float(string='Product Threeshold',
                                      config_parameter=
                                      'sale_settings.product_threeshold')
    product_threeshold_bool=fields.Boolean(string='Product Threeshold',
                        config_parameter='sale_settings.product_threeshold_bool')
