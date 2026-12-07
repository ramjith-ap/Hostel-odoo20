# -*- coding: utf-8 -*-
"""module to represent cleaning service"""
from odoo import models,fields,api
import datetime

from odoo.exceptions import UserError


class CleaningService(models.Model):
    """Class to represent cleaning service"""
    _name = 'cleaning.service'
    _description = 'Cleaning Service'
    _inherit = ['mail.activity.mixin','mail.thread']

    room_id = fields.Many2one(comodel_name='hostel.room',string='Room',
                              required=True,help="Room number  to clean",
                              check_company=True)
    start_time = fields.Datetime(string='Start Time',
                                 help="Start time of cleaning service",
                                 required=True)
    user_id = fields.Many2one(comodel_name='res.users',string='Staff',
                                 readonly=True,help="cleaning user",
                              check_company=True)
    state = fields.Selection([('new','New'),('assigned','Assigned'),
                              ('done','Done')],string='Status',readonly=True,
                             default='new')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')

    def action_assign_cleaning_service(self):
        #@todo activity creation completion
        """Function to assign cleaning service"""
        for record in self:
            record.room_id.sudo().activity_schedule(
                activity_type_id=self.env.ref
                ('hostel_management.to_clean_activity_data').id,
                summary='Clean Room',
                user_id=self.env.user.id,
                is_clean=True,
                room_id=record.room_id.id,
            )
            record.user_id = self.env.user.id
            record.state = 'assigned'

    def action_done_cleaning(self):
        """Function to declare action for done button"""
        for record in self:
            record.state = 'done'
        activities = (self.env['mail.activity'].search([('is_clean', '=', True)]).
                    filtered(lambda record: record.
                             room_id == self.room_id.id))
        for activity in activities:
            if activity.user_id.id==self.env.user.id:
                activity.action_done()

    @api.onchange('start_time')
    def _check_cleaning_tolerance(self):
        for record in self:
           cleaning_tolerance = self.env['ir.config_parameter'].sudo().get_int(
                'hostel_settings.cleaning_tolerance')
           cleaning_reqs = self.search(
                [('room_id', '=', record.room_id.id)])
           if cleaning_reqs:
               last_cleaned = max(
                   cleaning_reqs.mapped('start_time')).date()
               next_clean = last_cleaned + datetime.timedelta(
                   days=cleaning_tolerance)
               if next_clean >(record.start_time).date() :
                  raise UserError("Already cleaned within tolerance period")
           else:
               pass

    @api.depends('user_id', 'room_id.number')
    def _compute_display_name(self):
        """method  to change the display name  to student id and student  name"""
        for record in self:
            room = record.room_id.number
            if record.user_id:
                room = room +f" -{record.user_id.name}"
            record.display_name = room
