# -*- coding: utf-8 -*-
"""""sale order  model"""
from odoo import  models



class SaleOrder(models.Model):
    """sale order model class"""
    _inherit = 'sale.order'

    def action_create_task(self):
        """method defining action to create task """
        if self.project_id:
            project=self.project_id
        else:
            project=self.env['project.project'].create({
                'name': self.name,
                'sale_order_id': self.id,
                'partner_id':self.partner_id.id
            })
        milestones = self.order_line.mapped('milestone')
        no_duplicate=[]
        for i in milestones:
            if i not in no_duplicate and i!=0:
                no_duplicate.append(i)
        for milestone in no_duplicate:
            tasks = self.project_id.task_ids.filtered(lambda t: t.milestone == milestone)
            lines=self.order_line.filtered(lambda l: milestone == l.milestone)
            if not tasks:
                task=self.env['project.task'].create({
                    'project_id': project.id,
                    'name':"Milestone"+f" -{milestone}",
                    'sale_order_id': self.id,
                    'partner_id':self.partner_id.id,
                    'milestone': milestone,
                })
                for line in lines:
                    self.env['project.task'].create({
                        'parent_id': task.id,
                        'name':"Milestone"+f" -{milestone} "+line.product_id.name,
                        'project_id': project.id,
                        'sale_order_id': self.id,
                        'product_id': line.product_id.id
                    })
            else:
                products = self.project_id.task_ids.mapped("product_id")
                for line in lines:
                    if line.product_id.id not in products:
                        task=self.env['project.task'].create({
                            'parent_id': tasks.id,
                            'name': "Milestone" + f" -{milestone} " + line.product_id.name,
                            'project_id': project.id,
                            'sale_order_id': self.id,
                            'product_id': line.product_id.id
                        })

        self.project_id=project.id

