import io
import json
from odoo import fields, models
from odoo.tools import date_utils, json_default
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter

class HostelReportXlsx(models.TransientModel):
    """ Wizard for hostel report xlsx """
    _name = 'hostel.report.xlsx'
    _description = 'hostel xlsx Report Wizard'
    student_ids=fields.Many2many('hostel.students',string='Students')
    room_ids=fields.Many2many('hostel.room',string='Room')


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
            'data': {'model': 'hostel.report.xlsx',
                     'options': json.dumps(data,default=json_default),
                     'output_format': 'xlsx',
                     'report_name': 'Students report xlsx'},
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
        header = workbook.add_format({'font_color': '#000000','align': 'top'})
        worksheet.merge_range('A1:I3', 'STUDENTS REPORT',header_main)
        worksheet.write('A4:A4', 'Students', header_bold)
        worksheet.write('H4:H4', 'Rooms', header_bold)
        worksheet.write('I4:I4',data['rooms'])
        worksheet.write('B4:B4',data['students'])
        worksheet.write(5,0,'SL.NO',header)
        worksheet.write(5,1,'Name',header)
        worksheet.write(5,2,'Pending Amount',header)
        worksheet.write(5,3,'Room',header)
        worksheet.write(5,4,'Invoice Status',header)
        x=6
        print(data['report'])
        for record in data['report']:
            worksheet.write(x,0,record['name'])
            x+=1

        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
