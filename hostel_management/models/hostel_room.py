# -*- coding: utf-8 -*-
"""Module to represent a hostel room"""

from datetime import date
import calendar
from odoo import fields, models, api
from odoo.tools.safe_eval import datetime



class HostelRoom(models.Model):
    """Class to represent a hostel room"""
    _name = 'hostel.room'
    _description = 'Hostel Room'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'number'

    name = fields.Char(string='Name', tracking=True, help='Room Name')
    number = fields.Char(string='Number',
                              tracking=True,
                              default=lambda self: ('New'),
                              help='Room Number',readonly=True)
    type = fields.Selection([('single','Single'),('double','Double')],
                            string='Type', tracking=True,required=True,
                            help='Room Type')
    number_of_beds = fields.Integer(string='Number of Beds',
                                    tracking=True,
                                    help='Number of Beds',
                                    default=1,
                                    required=True)
    base_rent = fields.Monetary(string='Base Rent',
                               tracking=True,
                               help='Base Rent')
    room_facilities_ids = fields.Many2many('hostel.facility',
                                           string='Facilities',
                                           tracking=True,
                                           help='Facility Used in room')
    status = fields.Selection([('empty', 'Empty'),
                               ('partial', 'Partial'),
                               ('full', 'Full')],
                              string='Status',
                              tracking=True,
                              help='Status',
                              compute='_compute_status',store=True)
    student_ids = fields.One2many('hostel.students',
                                  'room_id',
                                  string='Students in room',
                                  tracking=True,
                                  help='Students in room ')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 tracking=True,
                                 help='Company ')
    currency_id = fields.Many2one('res.currency',
                                  string='Currency',
                                  related='company_id.currency_id',
                                  help='Currency ')
    students_count = fields.Integer(string='Number of Students',
                                    compute='_student_count',default=0)
    total_rent = fields.Integer(string='Total Rent',
                                 compute='_compute_total_rent',
                                 inverse='_inverse_total_rent',)
    invoice_ids=fields.One2many('account.move',
                                inverse_name='room_id')
    invoice_count=fields.Integer(string='Invoice Count',
                                 compute='_compute_invoice_count',)
    daily_rent = fields.Integer(compute='_compute_daily_rent')
    pending_amount = fields.Integer(string='Pending Amount',compute='_compute_pending_amount')
    cleaning_ids = fields.One2many(comodel_name='cleaning.service',inverse_name='room_id')
    is_cleaning =fields.Boolean(string='Is Cleaning',default=False,compute='_compute_is_cleaning')


    @api.model_create_multi
    def create(self, vals):
        """Method to give default sequencing for rooms created"""
        for val in vals:
            if val.get('number', ('New')) == ('New'):
                val['number'] = (self.env['ir.sequence']
                                      .next_by_code('hostel.room'))
        return super().create(vals)

    @api.depends('students_count','number_of_beds')
    def _compute_status(self):
        """Method to calculate status of room"""
        for record in self:
            if record.students_count == 0:
                record.status = 'empty'
            elif record.students_count == record.number_of_beds:
                record.status = 'full'
            else:
                record.status = 'partial'

    @api.depends('student_ids')
    def _student_count(self):
        """Method to calculate student count in room"""
        for record in self:
            record.students_count = len(record.student_ids)


    @api.depends('room_facilities_ids','base_rent')
    def _compute_total_rent(self):
        """method to calculate total rent of room"""
        for record in self:
            record.total_rent = sum(record.room_facilities_ids.mapped
                                    ('monthly_charge'))+record.base_rent



    def _inverse_total_rent(self):
        """method to inverse total rent of room"""
        for record in self:
            record.base_rent =(record.total_rent-
                               sum(record.room_facilities_ids.mapped
                                   ('monthly_charge')))

    @api.depends('invoice_ids')
    def _compute_invoice_count(self):
        """method to compute invoice count"""
        for record in self:
            record.invoice_count =self.env[
                'account.move'].search_count([
                ('room_id','=',self.id)])

    @api.depends('total_rent','base_rent','room_facilities_ids')
    def _compute_daily_rent(self):
        for record in self:
            record.daily_rent = record.total_rent/(calendar.monthrange
            (date.today().year,date.today().month)[1])

    @api.depends('invoice_ids')
    def _compute_pending_amount(self):
        for record in self:
            pending_amounts=((self.env['account.move'].
             search([('room_id', '=', record.id),
                     ('move_type', '=', 'out_invoice'),]))
                      .mapped('amount_residual_signed'))
            record.pending_amount=sum(pending_amounts)

    @api.depends('cleaning_ids')
    def _compute_is_cleaning(self):
            for record in self:
                cleaning_requests=record.cleaning_ids.room_id.ids
                requests = (self.env['cleaning.service'].
                            search([('room_id', 'in', cleaning_requests)]))
                counter = 0
                for request in requests:
                    if request.state == 'assigned':
                        counter += 1
                if counter > 0:
                    record.is_cleaning = True
                else:
                    record.is_cleaning = False



    def create_invoice_button_action(self):
        """Method to create invoice each students in room"""
        if self:
            for record in self:
                val = record.student_ids.ids
                for i in val:
                    if self.env['hostel.students'].browse(i).partner_id.id in \
                            self.env['account.move'].search(
                                [('room_id', '=', self.id)]).partner_id.ids:
                        # student with id i have invoice
                        for inv in self.env['account.move'].search(
                                [('room_id', '=', self.id)]).ids:
                            if ((self.env['account.move'].browse(
                                    inv).invoice_date).month == datetime.date.
                                    today().month):
                                pass
                            #    invoice exist for this month
                            else:
                                # no invoice in this month
                                invoice=self.env['account.move'].create({
                                    'partner_id': self.env['hostel.students'].
                                    browse(i).partner_id.id,
                                    'move_type': 'out_invoice',
                                    'room_id': self.id,
                                    'invoice_date': datetime.date.today(),
                                    'invoice_line_ids': [
                                        (fields.Command.create({
                                            'product_id': self.env.ref
                                            ('hostel_management.rental_product').id,
                                            'price_unit': record.total_rent}
                                        ))]
                                })
                                invoice.action_post()

                    else:
                        #  student with id dont have invoice
                        invoice=self.env['account.move'].create({
                            'partner_id': self.env['hostel.students'].
                            browse(i).partner_id.id,
                            'move_type': 'out_invoice',
                            'room_id': self.id,
                            'invoice_date': datetime.date.today(),
                            'invoice_line_ids': [(fields.Command.create({
                                'product_id': self.env.ref
                                ('hostel_management.rental_product').id,
                                'price_unit': record.daily_rent * (
                                        (calendar.monthrange
                                        (date.today().year, date.today().month)[
                                            1]) - self.env[
                                            'hostel.students'].browse(
                                    i).assigned_date.day)}
                            ))]
                        })
                        invoice.action_post()
        else:
            print('no self')
            room = (
                self.env['hostel.room'].search([('student_ids', '!=', False)]))
            rooms = room.ids
            for record in rooms:
                val = self.env['hostel.room'].browse(record).student_ids.ids
                for i in val:
                    if self.env['hostel.students'].browse(i).partner_id.id in \
                            self.env['account.move'].search(
                                [('room_id', '=', record)]).partner_id.ids:
                        # student with id i have invoice
                        for inv in self.env['account.move'].search(
                                [('room_id', '=', record)]).ids:
                            if ((self.env['account.move'].browse(
                                    inv).invoice_date).month == datetime.date.
                                    today().month):
                                # print(calendar.monthrange(date.today().year,
                                # date.today().month)[1])
                                pass
                            #    invoice exist for this month
                            else:
                                # no invoice in this month
                                invoice=self.env['account.move'].create({
                                    'partner_id': self.env['hostel.students'].
                                    browse(i).partner_id.id,
                                    'move_type': 'out_invoice',
                                    'room_id': record,
                                    'invoice_date': datetime.date.today(),
                                    'invoice_line_ids': [
                                        (fields.Command.create({
                                            'product_id': self.env.ref
                                            ('hostel_management.rental_product').id,
                                            'price_unit': self.env[
                                                'hostel.room'].browse(
                                                record).total_rent}
                                        ))]
                                })
                                invoice.action_post()

                    else:
                        #  student with id dont have invoice
                        invoice=self.env['account.move'].create({
                            'partner_id': self.env['hostel.students'].
                            browse(i).partner_id.id,
                            'move_type': 'out_invoice',
                            'room_id': record,
                            'invoice_date': datetime.date.today(),
                            'invoice_line_ids': [(fields.Command.create({
                                'product_id': self.env.ref
                                ('hostel_management.rental_product').id,
                                'price_unit': self.env['hostel.room'].browse(
                                    record).daily_rent * (
                                                      (calendar.monthrange
                                                      (date.today().year,
                                                       date.today().month)[
                                                          1]) - self.env[
                                                          'hostel.students'].browse(
                                                  i).assigned_date.day)}
                            ))]
                        })
                        invoice.action_post()



    def room_invoice_stat_button_action(self):
        """method to  define invoice button action"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Invoice Stat',
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'domain' :[('room_id','=',self.id)]
            }
