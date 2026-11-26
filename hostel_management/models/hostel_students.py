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
                       tracking=True,copy=False)

    amount = fields.Float(string='Amount',
                          tracking=True,
                          help='Amount Pending')
    invoice_status = fields.Selection([('done', 'Done'),
                                       ('pending', 'Pending')],
                                      string=' Invoice Status',
                                      tracking=True,
                                      help=' Invoice Status',
                                      compute='_compute_invoice_status',
                                      store=True,)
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
                              tracking=True,copy=False,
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
    invoice_count = fields.Integer(string='Invoice Count',
                                   compute='_compute_invoice_count',)
    payment_status = fields.Selection(selection=[('not paid', 'Not Paid'),
                                                 ('paid','Paid')],
                                      compute='_compute_payment_status',
                                      store=True)
    monthly_amount = fields.Monetary(string='Monthly Amount',
                                     compute='_compute_monthly_amount')
    leave_ids = fields.One2many(comodel_name='hostel.leave.request',
                                inverse_name='student_id')


    @api.model_create_multi
    def create(self, vals):
        """Method to create a new hostel students codes"""
        for val in vals:
            if val.get('code',('New')) == ('New'):
                val['code'] = (self.env['ir.sequence']
                                       .next_by_code('hostel.student'))
        return super().create(vals)

    @api.depends('partner_id.invoice_ids.state')
    def _compute_invoice_status(self):
        """method to compute invoice status"""
        for record in self:
            invoices = (self.env['account.move'].
                        search([('partner_id', '=', record.partner_id.id),
                                ('move_type', '=', 'out_invoice'), ]))
            counter = 0
            if not invoices:
                record.invoice_status = False
            else:
                for invoice in invoices:
                    if invoice.state == 'draft':
                        counter += 1
                if counter > 0:
                    record.invoice_status = 'pending'
                else:
                    record.invoice_status = 'done'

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

    @api.depends('partner_id')
    def _compute_invoice_count(self):
        """method to compute invoice count"""
        for record in self:
            record.invoice_count =self.env[
                'account.move'].search_count([
                ('partner_id','=',record.partner_id.id),
                ('move_type','=','out_invoice'),])


    @api.ondelete(at_uninstall=False)
    def prevent_delete_student(self):
        """method to prevent deleting student record with alloted room"""
        for record in self:
            if record.room_id:
                raise UserError("Can't delete student with allocated room")

    def vaccate_room_button_action(self):
        """method to  define vaccate button action"""
        for record in self:
            cleaning_tolerance = (self.env['ir.config_parameter'].sudo().
                                  get_int('hostel_settings.cleaning_tolerance'))
            cleaning_reqs=(self.env['cleaning.service'].
                           search([('room_id','=',record.room_id.id)]))
            if record.room_id:
                if record.room_id.students_count - 1 ==0:
                    if cleaning_reqs:
                        last_cleaned = max(
                            cleaning_reqs.mapped('start_time')).date()
                        next_clean = last_cleaned + datetime.timedelta(
                            days=cleaning_tolerance)
                        if next_clean < fields.Date.today():
                            self.env['cleaning.service'].create({
                                'room_id': record.room_id.id,
                                'state': 'new',
                                'start_time': fields.Date.today(),
                            })
                        else:
                            print('no cleaning req')
                    else:
                        self.env['cleaning.service'].create({
                            'room_id': record.room_id.id,
                            'state': 'new',
                            'start_time': fields.Date.today(),
                        })
                record.room_id=False
                record.assigned_date=False


    @api.depends('partner_id.invoice_ids.payment_state')
    def _compute_payment_status(self):
        """method to compute payment status"""
        for record in self:
            invoices = (self.env['account.move'].
                        search([('partner_id', '=', record.partner_id.id),
                                ('move_type', '=','out_invoice'),]))
            counter = 0
            if not invoices:
                record.payment_status = False
            else:
                for invoice in invoices:
                    if invoice.payment_state != 'paid':
                        counter += 1
                if counter > 0:
                    record.payment_status = 'not paid'
                else:
                    record.payment_status = 'paid'

    @api.depends('room_id')
    def _compute_monthly_amount(self):
        """method to compute monthly amount"""
        for record in self:
            record.monthly_amount=record.room_id.total_rent

    def allot_room_button_action(self):
        """method to  define allot button action"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Allot Room',
            'res_model': 'allot.room',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_student_id':self.id},
        }

    def invoice_stat_button_action(self):
        """method to  define invoice button action"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Invoice Stat',
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'domain' :[('partner_id','=',self.partner_id.id),
                       ('move_type','=','out_invoice'),]
        }

    def create_portal_users(self):
        """method to create portal users"""
        for record in self:
            self.env['res.users'].create({
                'name': record.name,
                'login': record.name,
                'partner_id': record.partner_id.id
            })
