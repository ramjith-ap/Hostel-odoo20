import io
import json
from odoo import fields, models
from odoo.tools import date_utils, json_default
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter

class EmployeeAttendanceReport(models.TransientModel):
    """ Wizard for hostel report xlsx """
    _name = 'hostel.report.xlsx'
    _description = 'hostel Attendance Report Wizard'
    students_id=fields.Many2one('hostel.students',string='Students')
    room_id=fields.Many2one('hostel.room',string='Room')


    def action_print_xlsx(self):
            data={}
            return {
                'type': 'ir.actions.report',
                'data': {'model': 'hostel.report.xlsx',
                         'options': json.dumps(data,default=json_default),
                         'output_format': 'xlsx',
                         'report_name': 'Attendance Report',
                         },
                'report_type': 'xlsx',
            }
    def get_xlsx_report(self, data, response):
        """
        Print the XLSX report
        Returns: None
        """
        print("hi")
        query = """select number from hostel_room"""
        self.env.cr.execute(query)
        docs = self.env.cr.dictfetchall()
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('docs')
        sheet.set_column(1, 1, 15)
        sheet.set_column(2, 2, 15)
        border = workbook.add_format({'border': 1})
        green = workbook.add_format({'bg_color': '#28A828', 'border': 1})
        red = workbook.add_format({'bg_color': '#ff3333', 'border': 1})
        rose = workbook.add_format({'bg_color': '#DA70D6', 'border': 1})
        head = workbook.add_format(
            {'bold': True, 'font_size': 30, 'align': 'center'})
        date_size = workbook.add_format(
            {'font_size': 12, 'bold': True, 'align': 'center'})
        sheet.merge_range('C3:K6', 'Attendance Report', head)
        sheet.write(2, 12, '', green)
        sheet.write(2, 13, 'Present')
        sheet.write(4, 12, '', red)
        sheet.write(4, 13, 'Absent')
        sheet.write(6, 12, '', rose)
        sheet.write(6, 13, 'Half Day')
        sheet.merge_range('B16:B17', 'Sl.No', border)
        sheet.merge_range('C16:C17', 'Employee', border)
        row = 15
        col = 2
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
