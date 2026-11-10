# -*- coding: utf-8 -*-
"""This module represent model of hostel students"""
import datetime
from odoo import api, fields, models
from odoo.exceptions import UserError


class HostelStudents(models.Model):
    """Class to represent a hostel students"""
    _name = 'hostel.students'
    _description = 'Hostel Students'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _inherits = {'res.partner': 'partner_id'}

    code = fields.Char(string='Code', default=lambda self: ('New'),
                       tracking=True, readonly=True,copy=False)

    amount = fields.Float(string='Amount',
                          tracking=True,
                          help='Amount Pending')
    invoice_status = fields.Selection([('paid', 'Paid'),
                                       ('pending', 'Pending')],
                                      string=' Invoice Status',
                                      tracking=True,
                                      help=' Invoice Status')
    dob = fields.Date(string='Date of Birth',
                      tracking=True,
                      default=datetime.date.today(),
                      help='Date of Birth Of Student')
    age = fields.Integer(string='Age',
                         readonly=True,
                         compute='_compute_age',
                         tracking=True,
                         help='Age (Auto-Calculated from dob)')
    room_id = fields.Many2one('hostel.room',
                              string='Room',
                              readonly=True,
                              tracking=True,
                              help='Room where this student belongs to',
                              ondelete='set null',)
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')],
                              string='Gender',
                              tracking=True,
                              help='Gender of student')
    assigned_date = fields.Date(string='Assigned Date',
                              tracking=True,
                              help='Date of Joining')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 tracking=True,
                                 help='Company ')
    partner_id = fields.Many2one(comodel_name='res.partner',
                                 required=True,
                                 string='Partner',
                                 ondelete='cascade',
                                 tracking=True,
                                 help='Partner')

    @api.model_create_multi
    def create(self, vals):
        """Method to create a new hostel students codes"""
        for val in vals:
            if val.get('code',('New')) == ('New'):
                val['code'] = (self.env['ir.sequence']
                                       .next_by_code('hostel.student'))
        return super().create(vals)

    @api.depends('dob')
    def _compute_age(self):
        """method to compute age from ddate of birth"""
        for record in self:
            if record.dob:
                record.age = fields.Date.today().year - record.dob.year
                if fields.Date.today().month < record.dob.month:
                    record.age = record.age - 1
            else:
                raise UserError("Please enter a valid date of birth")

    @api.depends('partner_id.name', 'code')
    def _compute_display_name(self):
        """method  to change the display name  to student id and student  name"""
        for record in self:
            name = record.code
            if record.partner_id.name:
                name = name +f" -{record.partner_id.name}"
            record.display_name = name

    def allot_room_btn_action(self):
        """ allot room button action"""
        for record in self:
            if not record.room_id:
                record.room_id = (self.env['hostel.room'].search(
                    ['|',('status', '=', 'empty'),
                     ('status', '=', 'partial')],limit=1))
                if not record.room_id:
                    raise UserError("No Vaccant Rooms Are Available")
                record.room_id.message_post(
                    body=("New student is allotted to this room"))
                record.assigned_date = fields.Date.today()
