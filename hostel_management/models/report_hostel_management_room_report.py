from odoo import fields, models, api
class report_hostel_management_room_report(models.AbstractModel):
    _name = 'report.hostel_management.room_report'

    @api.model
    def _get_report_values(self, docids, data=None):
        print(data.get('report'))
        return {
            'report':data.get('report'),
            'doc_ids': docids,
            'doc_model': 'hostel.room',
            'data': data,
        }