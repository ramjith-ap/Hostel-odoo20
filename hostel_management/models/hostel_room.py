from odoo import fields,models,api,_

class Hostel_Room(models.Model):
    _name = 'hostel.room'
    _description = 'Hostel Room'
    _inherit = ['mail.thread', 'mail.activity.mixin']





    name = fields.Char(string='Name')
    room_number = fields.Char(string='Room Number',default=lambda self: ('New'))
    room_type = fields.Char(string='Room Type')
    number_of_beds= fields.Integer(string='Number of Beds')
    base_rent=fields.Integer(string='Base Rent')
    room_facilities_ids=fields.Many2many('hostel.facility')
    status=fields.Selection([('empty','Empty'),('partial','Partial'),('full','Full')],string='Status')
    student_ids=fields.One2many('hostel.students','room_id',string='Students')

    @api.model_create_multi
    def create(self, vals):
        if vals.get('room_number',_('New')) ==_('New'):
            vals['room_number'] = self.env['ir.sequence'].next_by_code('hostel.room')
        return super(Hostel_Room, self).create(vals)