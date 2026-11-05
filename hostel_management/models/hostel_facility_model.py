from odoo import models, api, fields
from odoo.exceptions import UserError



class HostelFacility(models.Model):
    _name = 'hostel.facility'
    _description = 'Hostel Facility'

    name = fields.Char(required=True)
    monthly_charge = fields.Float(required=True,default=10)
    company_id = fields.Many2one('res.company',string='Company',default=lambda self: self.env.company)
    currency_id = fields.Many2one('res.currency',string='Currency',default=lambda self: self.env.company.currency_id)




    @api.constrains('monthly_charge')
    def _check_monthly_charge(self):
        for record in self:
            if record.monthly_charge <= 0:
                raise UserError("Please enter a valid monthly charge")


