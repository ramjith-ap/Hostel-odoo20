# -*- coding: utf-8 -*-
"""""sale order  model"""
from odoo import  models,fields,api
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    """sale order model class"""
    _inherit = 'sale.order'

    projects_ids = fields.Many2many('project.project', string='Projects')
    is_visible = fields.Boolean(string='Is Visible',compute='_compute_is_visible',default=False)

    def create_task(self):
            for project in self.projects_ids:
                self.project_id=project.id
                tasks=self.env['project.task'].search([('project_id','=',project.id)]).filtered(lambda task:task.sale_order_id_id.id==self.id)
                added_products=[]
                if tasks:
                    raise UserError('Task already exists')
                else:
                    main_task=self.env['project.task'].create({
                        'project_id': project.id,
                        'name': "SO" + f"/{self.name}" + f" - {self.partner_id.name}",
                        'sale_order_id_id': self.id,
                        'partner_id': self.partner_id.id,
                        'description':"  task related to "+f" {self.name}",
                        'user_ids':self.user_id
                    })
                    for line in self.order_line.sorted('price_subtotal',reverse=True) :
                        added_products.append(line.product_id.id)
                        if line.product_id.id not in added_products:
                            sub_task=self.env['project.task'].create({
                                'project_id': project.id,
                                'name':  f"{line.product_id.name} - " +"QTY: " +f" {line.product_uom_qty}",
                                'sale_order_id_id': self.id,
                                'partner_id': self.partner_id.id,
                                'description': "  task related to " + f" {self.name}",
                                'parent_id': main_task.id,
                                'user_ids': self.user_id,
                            })
                        else:
                            self.env['project.task'].create({
                                'project_id': project.id,
                                'name': f"{line.product_id.name} - " + "QTY: " + f" {line.product_uom_qty}",
                                'sale_order_id_id': self.id,
                                'partner_id': self.partner_id.id,
                                'description': "  task related to " + f" {self.name}",
                                'parent_id': sub_task.id,
                                'user_ids': self.user_id,
                            })
                    print(added_products)


    @api.depends()
    def _compute_is_visible(self):
        tasks = self.env['project.task'].search(
            [('project_id', '=',self.project_id.id)]).filtered(
            lambda task: task.sale_order_id_id.id == self.id)

        if self.projects_ids and self.state=='sale' and not tasks:
            self.is_visible=True
        else:
            self.is_visible=True