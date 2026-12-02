# -*- coding: utf-8 -*-
"""module config.settings"""
from ast import literal_eval
from odoo import models,fields
class ConfigSettings(models.TransientModel):
    """class to define the configuration settings model"""
    _inherit = 'res.config.settings'
    user_id = fields.Many2many(comodel_name='res.users',string='Users',)

    def set_values(self):
        super(ConfigSettings, self).set_values()
        self.env['ir.config_parameter'].sudo().set_int(
            'stock_settings.user_id',
            self.user_id
        )

    def get_values(self):
        res = super(ConfigSettings, self).get_values()
        user_id = self.env['ir.config_parameter'].sudo().get_int(
            'stock_settings.user_id'
        )
        res.update(
            user_id=[(6, 0, literal_eval(user_id))],
        )
        return res