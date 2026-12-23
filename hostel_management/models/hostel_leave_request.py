# -*- coding: utf-8 -*-

"""This module represent a model for a hostel facility leave request"""
import datetime
from odoo import api, fields, models
from odoo.exceptions import UserError

class HostelLeaveRequest(models.Model):
    """this class represent leave request model"""
    _name = 'hostel.leave.request'
    _description = 'Hostel Leave Request'
    _rec_name = 'student_id'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _check_company_auto = True



    student_id = fields.Many2one('hostel.students',string='Student',
                                 required=True,ondelete='cascade',
                                 check_company=True)
    from_date = fields.Date(string='From Date',required=True,
                            default=fields.Date.today())
    to_date = fields.Date(string='To Date',required=True,
                          default=fields.Date.today())
    status = fields.Selection([('new','New'),('approved','Approved'),
                               ('rejected','Rejected'),('cancelled','Cancelled')
                               ],string='Status',tracking=True,default='new',store=True)
    leave_type = fields.Selection([('home visit','Home Visit'),
                                   ('medical','Medical'),('personal','Personal')
                                      ,('other','Other')],string='Type',
                                  required=True,default='home visit',)
    duration = fields.Integer(string='Duration',required=True,
                              compute='_compute_duration')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')


    def approve_button_action(self):
        """ approve the leave request """
        for record in self:
            cleaning_tolerance = self.env['ir.config_parameter'].sudo().get_int(
                'hostel_settings.cleaning_tolerance')
            cleaning_reqs = self.env['cleaning.service'].search(
                [('room_id', '=', record.student_id.room_id.id)])
            if record.student_id.room_id:
                if record.student_id.room_id.students_count - 1 ==0:
                    if cleaning_reqs:
                        last_cleaned = max(
                            cleaning_reqs.mapped('start_time')).date()
                        next_clean = last_cleaned + datetime.timedelta(
                            days=cleaning_tolerance)
                        if next_clean < fields.Date.today():
                            self.env['cleaning.service'].create({
                                'room_id': record.student_id.room_id.id,
                                'state':'new',
                                'start_time':fields.Date.today()
                            })
                        else:
                            print('no cleaning req')
                    else:
                        self.env['cleaning.service'].create({
                            'room_id': record.student_id.room_id.id,
                            'state': 'new',
                            'start_time': fields.Date.today()
                        })
            record.status = 'approved'



    def reject_button_action(self):
        """ reject the leave request """
        for record in self:
            record.status = 'rejected'



    @api.depends('from_date','to_date')
    def _compute_duration(self):
        """method to compute duration"""
        for record in self:
            if record.from_date and record.to_date:
                record.duration = (record.to_date - record.from_date).days

    @api.constrains('from_date')
    def _check_from_date(self):
        """method to check if from date is less than today"""
        for record in self:
            if record.from_date < fields.Date.today():
                raise UserError("Please enter a valid from date")

    @api.constrains('to_date')
    def _check_to_date(self):
        """method to check if to date is less than from date"""
        for record in self:
            if record.to_date < record.from_date:
                raise UserError("Please enter a valid end date")


