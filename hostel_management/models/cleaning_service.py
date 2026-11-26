# -*- coding: utf-8 -*-
"""module to represent cleaning service"""
from odoo import models,fields,api

class CleaningService(models.Model):
    """Class to represent cleaning service"""
    _name = 'cleaning.service'
    _description = 'Cleaning Service'
    _inherit = ['mail.activity.mixin','mail.thread']

    room_id = fields.Many2one(comodel_name='hostel.room',string='Room',
                              required=True,help="Room number  to clean")
    start_time = fields.Datetime(string='Start Time',
                                 help="Start time of cleaning service",
                                 required=True)
    user_id = fields.Many2one(comodel_name='res.users',string='Staff',
                                 readonly=True,help="cleaning user")
    state = fields.Selection([('new','New'),('assigned','Assigned'),
                              ('done','Done')],string='Status',readonly=True,
                             default='new')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')

    def action_assign_cleaning_service(self):
        """Function to assign cleaning service"""
        for record in self:
            record.room_id.sudo().activity_schedule(
                activity_type_id=4,
                summary='Clean Room',
                user_id=self.env.user.id,
            )
            record.user_id = self.env.user.id
            record.state = 'assigned'

    def action_done_cleaning(self):
        """Function to declare action for done button"""
        for record in self:
            record.state = 'done'

    @api.constrains('room_id','start_time')
    def _check_cleaning_tolerance(self):