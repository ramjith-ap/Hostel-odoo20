"""module account move"""
from odoo import models, fields, api
from odoo.orm.commands import Command

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_create_po(self):
        source_orders=self.line_ids.purchase_line_id.order_id
        print(source_orders)
        if source_orders:
            pass
        else:
            for record in self:
             line_list=[]
             for lines in record.invoice_line_ids:
                    line_list.append({
                     'product_id': lines.product_id.id,
                     'product_qty': lines.quantity,
                     'price_unit': lines.price_unit,
                 })
             print(line_list)
             po=self.env['purchase.order'].create({
                 'partner_id':record.partner_id.id,
                 'partner_ref':record.name,
                 'order_line':[Command.create(val) for val in line_list],
                 'date_approve':fields.Datetime.now(),
                 'user_id': self.env.user.id,
             })
             print('done')