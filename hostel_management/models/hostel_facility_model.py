# -*- coding: utf-8 -*-
"""This module represent a hostel facility model and functions"""

from odoo import models, api, fields
from odoo.exceptions import UserError


class HostelFacility(models.Model):
    """A class to represent a hostel facility"""
    _name = 'hostel.facility'
    _description = 'Hostel Facility'

    name = fields.Char(required=True, string="Name",
                       help='Name of the Facility')
    monthly_charge = fields.Monetary(required=True, default=10,
                                     string='Monthly Charge',
                                     help='Monthly Charge Of facility')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')
    currency_id = fields.Many2one('res.currency',
                                  string='Currency',
                                  related='company_id.currency_id',
                                  help='Currency ')

    @api.constrains('monthly_charge')
    def _check_monthly_charge(self):
        """Check if monthly charge is greater than zero if not raise error"""
        for record in self:
            if record.monthly_charge <= 0:
                raise UserError("Please enter a valid monthly charge")



