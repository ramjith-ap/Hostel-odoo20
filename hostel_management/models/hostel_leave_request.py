# -*- coding: utf-8 -*-

"""This module represent a model for a hostel facility leave request"""
from odoo import api, fields, models
from odoo.exceptions import UserError

class HostelLeaveRequest(models.Model):
    """this class represent leave request model"""
    _name = 'hostel.leave.request'
    _description = 'Hostel Leave Request'
    _rec_name = 'student_id'
    _inherit = ['mail.thread', 'mail.activity.mixin']



    student_id = fields.Many2one('hostel.students',string='Student',
                                 required=True,ondelete='cascade')
    from_date = fields.Date(string='From Date',required=True,
                            default=fields.Date.today())
    to_date = fields.Date(string='To Date',required=True,
                          default=fields.Date.today())
    status = fields.Selection([('new','New'),('approved','Approved'),
                               ('rejected','Rejected'),('cancelled','Cancelled')
                               ],string='Status',tracking=True,default='new')
    leave_type = fields.Selection([('home visit','Home Visit'),
                                   ('medical','Medical'),('personal','Personal')
                                      ,('other','Other')],string='Type',
                                  required=True,default='home visit')
    duration = fields.Integer(string='Duration',required=True,
                              compute='_compute_duration')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')


    def approve_button_action(self):
        """ approve the leave request """
        for record in self:
            if record.student_id.room_id:
                if record.student_id.room_id.students_count - 1 ==0:
                    self.env['cleaning.service'].create({
                        'room_id': record.student_id.room_id.id,
                        'state':'new'
                    })
            record.status = 'approved'



    def reject_button_action(self):
        """ reject the leave request """
        for record in self:
            record.status = 'rejected'


    # @api.constrains('from_date')
    # def _check_from_date(self):
    #     """method to check if from date is less than today"""
    #     for record in self:
    #         if record.from_date < fields.Date.today():
    #             raise UserError("Please enter a valid from date")

    @api.constrains('to_date')
    def _check_to_date(self):
        """method to check if to date is less than from date"""
        for record in self:
            if record.to_date < record.from_date:
                raise UserError("Please enter a valid end date")

    @api.depends('from_date','to_date')
    def _compute_duration(self):
        """method to compute duration"""
        for record in self:
            if record.from_date and record.to_date:
                record.duration = (record.to_date - record.from_date).days


