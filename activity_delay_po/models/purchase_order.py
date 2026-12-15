from odoo import fields, models, api
class PurchaseOrder(models.Model):
    """ Purchase Order """
    _inherit = ['mail.activity.mixin','mail.thread','purchase.order']
    _description = 'Purchase Order'

    def _cron_create_activity(self):
        for order in self.search([('state','=','purchase')]):
            for picks in order.picking_ids:
                if picks.date_deadline and order.receipt_status != 'full':
                    if (picks.date_deadline).date() <fields.Date.today():
                       users = self.env.ref("purchase.group_purchase_manager").user_ids
                       for user in users:
                           if str(order.id) not in user.activity_ids.mapped('po_id'):
                              user.activity_schedule(
                                    activity_type_id=self.env.ref
                                    ('activity_delay_po.delay_po_activity').id,
                                    summary='please check and validate the reception of '+f" -{order.name} ",
                                    user_id=user.id,
                                    po_id=order.id,
                                    res_model_id=self.env['ir.model']._get_id(self._name),
                                    res_id= order.id
                                )
