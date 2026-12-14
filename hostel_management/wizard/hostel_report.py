# -*- coding: utf-8 -*-
"""module hostel report transient model"""
import io
import json
from odoo import fields, models
from odoo.tools import  json_default
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter

class HostelReport(models.TransientModel):
    """class to manage wizard model for report"""
    _name = 'hostel.report'

    room_ids = fields.Many2many(comodel_name='hostel.room',string='Room')
    student_ids = fields.Many2many(comodel_name='hostel.students',
                                   string='Student')
    company_id = fields.Many2one('res.company',
                                 string='Company',
                                 default=lambda self: self.env.company,
                                 help='Company ')
    currency_id = fields.Many2one('res.currency',
                                  string='Currency',
                                  related='company_id.currency_id',
                                  help='Currency ',
                                  store=True)

    def action_print_pdf(self):
        """method  to run query and send to return results"""
        query = """select p.name AS name,
                          coalesce(r.pending_amount,0) AS pending_amount,
                          r.number AS room,
                          s.invoice_status AS invoice_status
                  from hostel_students s
                  join res_partner p ON p.id = s.partner_id
                  left join hostel_room r ON r.id = s.room_id
                  where 1=1
               """
        params=[]
        if self.room_ids:
            query +=" AND s.room_id = ANY (%s)"
            params.append(self.room_ids.ids)
        if self.student_ids:
            query +=" AND s.id = ANY (%s)"
            params.append(self.student_ids.ids)
        self.env.cr.execute(query,params)
        report = self.env.cr.dictfetchall()
        students=','.join(self.student_ids.mapped('name'))
        rooms=','.join(self.room_ids.mapped('number'))
        data = {'students':students or 'All',
                'rooms':rooms or 'All',
                'report': report,
                'currency':self.currency_id.id}
        return (self.env.ref('hostel_management.hostel_room_report').
                report_action(None,data=data,))

    def _get_report_name(self):
        self.ensure_one()
        return "hostel"

    def action_print_xlsx(self):
        query = """select p.name AS name,
                                          coalesce(r.pending_amount,0) AS pending_amount,
                                          r.number AS room,
                                          s.invoice_status AS invoice_status
                                  from hostel_students s
                                  join res_partner p ON p.id = s.partner_id
                                  left join hostel_room r ON r.id = s.room_id
                                  where 1=1
                               """
        params = []
        if self.room_ids:
            query += " AND s.room_id = ANY (%s)"
            params.append(self.room_ids.ids)
        if self.student_ids:
            query += " AND s.id = ANY (%s)"
            params.append(self.student_ids.ids)
        self.env.cr.execute(query, params)
        report = self.env.cr.dictfetchall()
        students = ','.join(self.student_ids.mapped('name'))
        rooms = ','.join(self.room_ids.mapped('number'))
        data={'report': report,
              'students': students or 'All',
              'rooms': rooms or 'All',}
        return {
            'type': 'ir.actions.report',
            'data': {'model': 'hostel.report',
                     'options': json.dumps(data,default=json_default),
                     'output_format': 'xlsx',
                     'report_name': 'Students report'},
            'report_type': 'xlsx',
        }
    def get_xlsx_report(self, data, response):
        """
        Print the XLSX report
        Returns: None
        """
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        worksheet=workbook.add_worksheet("Students Report")
        header_main = workbook.add_format({'bold': True, 'pattern': 1, 'bg_color': '#AAAAAA','align': 'center'})
        header_bold = workbook.add_format({'bold': True, 'font_color': '#000000','align': 'top'})
        border_header = workbook.add_format({'border': 1,'bold' : True})
        border = workbook.add_format({'border': 1})
        worksheet.merge_range('A1:M3', 'STUDENTS REPORT',header_main)
        worksheet.write('A4:A4', 'Students', header_bold)
        worksheet.write('H4:H4', 'Rooms', header_bold)
        worksheet.write('I4:I4',data['rooms'])
        worksheet.write('B4:B4',data['students'])
        worksheet.write_row(5,0,['SL.NO','Name','Pending Amount','Room','Invoice Status'],border_header)
        worksheet.set_column(0,4,20)
        for index ,line in enumerate(data['report']):
            worksheet.write_row(6 + index,0,[
            index + 1,
            line['name'],
            line['pending_amount'],
            line['room'],
            line['invoice_status'] or '',
            ],border)
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()

