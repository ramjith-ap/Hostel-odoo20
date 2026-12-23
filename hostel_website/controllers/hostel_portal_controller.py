from odoo import http
from odoo.http import request, Controller
class HostelLeave(http.Controller):

    @http.route('/my/leaves', auth="public", type='http',
                    website=True)
    def leave_portal(self):
        """Get leaves to portal."""
        current_user=request.env.user
        leave_requests=request.env['hostel.leave.request'].sudo().search([('student_id.partner_id','=',current_user.partner_id.id)])
        return request.render('hostel_website.portal_my_leaves',{'leave_requests':leave_requests,
                                                                 'page_name':'Leave Requests'})