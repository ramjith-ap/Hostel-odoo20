# -*- coding: utf-8 -*-

"""module to  extend partner model """
from odoo import fields, models
class HostelContacts(models.Model):
    """A class to extend contact model"""
    _inherit = 'res.partner'

    student_ids = fields.One2many(comodel_name='hostel.students',
                                  inverse_name='partner_id')

    def create_portal_users(self):
        """method to create portal users"""
        for record in self:
            print('hai')
            if record.student_ids:
               self.env['res.users'].create({
                   'name': record.name,
                   'login': record.name,
               })
            else:
                print('not student')