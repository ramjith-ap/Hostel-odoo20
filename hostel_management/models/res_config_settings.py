# -*- coding: utf-8 -*-
"""module config.settings"""
from odoo import models,fields
class ConfigSettings(models.TransientModel):
    """class to define the configuration settings model"""
    _inherit = 'res.config.settings'

    cleaning_tolerance=fields.Integer(string='Cleaning Tolerance',
                                      config_parameter=
                                      'hostel_settings.cleaning_tolerance')
