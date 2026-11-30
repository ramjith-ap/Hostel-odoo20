# -*- coding: utf-8 -*-
"""module to represent res_partner"""
from odoo import fields, models, api
from odoo.orm.commands import Command


class ResPartners(models.Model):
    """Class to represent res_partners"""
    _inherit = 'res.partner'
    product_ids=fields.Many2many(comodel_name='product.product',
                                 string='Products',readonly=True )
    is_product_threeshold=fields.Boolean(string='Product Threeshold',
                                         default=False,
                                         compute='compute_is_product_threeshold')

    def action_recalculate(self):
        """Recalculate product threeshold"""
        for record in self:
            product_threeshold = (self.env['ir.config_parameter'].sudo().
                                  get_float('sale_settings.product_threeshold'))
            print(product_threeshold)
            products=((self.env['sale.report'].
                      search([('partner_id','=', self.id)])
                      .filtered(lambda p: p.
                                product_uom_qty >= product_threeshold)).
                      product_id)

            record.product_ids=[Command.set(products.ids)]

    def action_add_so(self):
        """Add So button action"""
        product_threeshold = (self.env['ir.config_parameter'].sudo().
                              get_float('sale_settings.product_threeshold'))
        order_line_list = []
        for record in self:
            for product in record.product_ids:
                order_line_list.append({
                    'product_id':product.id,
                    'product_uom_qty':product_threeshold
                })
        draft_so=self.sale_order_ids.filtered(lambda p: p.
                                              state=='draft')[:1]
        if draft_so:
            draft_so.write({
                'order_line':[Command.create(val) for val in order_line_list]
            })
            print('added to so')
        else:
                self.env['sale.order'].create({
                    'partner_id': self.id,
                    'date_order':fields.Datetime.now(),
                    'order_line':[Command.create(val) for val in order_line_list]
                })
                print('new so')
    @api.depends()
    def compute_is_product_threeshold(self):
        """Compute is_product_threeshold"""
        for record in self:
            is_threeshold =(self.env['ir.config_parameter'].sudo().
                                  get_bool
                            ('sale_settings.product_threeshold_bool'))
            record.is_product_threeshold=is_threeshold