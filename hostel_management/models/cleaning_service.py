# -*- coding: utf-8 -*-
"""module to represent cleaning service"""
from odoo import models,fields


class CleaningService(models.Model):
    _name = 'cleaning.service'
    _description = 'Cleaning Service'

    room_id = fields.Many2one(comodel_name='hostel.room',string='Room',required=True,help="Room number  to clean")
    start_time = fields.Datetime(string='Start Time',help="Start time of cleaning service")
    partner_id = fields.Many2one(comodel_name='res.partner',string='Partner',readonly=True,help="cleaning user")
    state = fields.Selection([('new','New'),('assigned','Assigned'),('done','Done')],string='Status')

    def action_assign_cleaning_service(self):
        for record in self:
            record.partner_id = self.env.user.partner_id

    def action_done_cleaning(self):
        for record in self:
            record.state = 'done'