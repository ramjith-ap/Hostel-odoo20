from odoo import models, api, fields



class HostelFacility(models.Model):
    _name = 'hostel.facility'
    _description = 'Hostel Facility'

    name = fields.Char(required=True)
    monthly_charge = fields.Float(required=True)
