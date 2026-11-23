# -*- coding: utf-8 -*-
"""module to represent cleaning service"""
from odoo import models,fields


class CleaningService(models.Model):
    """Class to represent cleaning service"""
    _name = 'cleaning.service'
    _description = 'Cleaning Service'

    room_id = fields.Many2one(comodel_name='hostel.room',string='Room',
                              required=True,help="Room number  to clean")
    start_time = fields.Datetime(string='Start Time',
                                 help="Start time of cleaning service")
    partner_id = fields.Many2one(comodel_name='res.partner',string='Partner',
                                 readonly=True,help="cleaning user")
    state = fields.Selection([('new','New'),('assigned','Assigned'),
                              ('done','Done')],string='Status',readonly=True,default='new')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')

    def action_assign_cleaning_service(self):
        """Function to assign cleaning service"""
        for record in self:
            record.partner_id = self.env.user.partner_id

    def action_done_cleaning(self):
        """Function to declare action for done button"""
        for record in self:
            record.state = 'done'