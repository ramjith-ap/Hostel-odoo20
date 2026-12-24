from odoo import http,_
from odoo.http import request, Controller
from collections import OrderedDict

class HostelLeave(http.Controller):

    @http.route('/my/leaves', auth="public", type='http',
                    website=True)
    def leave_portal(self,sortby=None,filterby=None):
        """Get leaves to portal with proper filter and sorting."""
        if not filterby:
            filterby = 'all'
        if not sortby:
            sortby = 'date'
        current_user=request.env.user
        searchbar_sortings = {
       'date': {'label': _('Date'), 'order': 'from_date desc'},
       'stage': {'label': _('Status'), 'order': 'status'},}
        order = searchbar_sortings[sortby]['order']

        domain = [('student_id.partner_id', '=', current_user.partner_id.id)]
        searchbar_filters = {
            'all': {'label': 'All', 'domain': []},
            'new': {
                'label': 'New',
                'domain': [('status', '=', 'new')]},
            'approved': {
                'label': 'Approved',
                'domain': [('status', '=', 'approved')]},
            'rejected': {
                'label': 'Rejected',
                'domain': [('status', '=', 'rejected')]},
            'cancelled': {
                'label': 'Cancelled',
                'domain': [('status', '=', 'cancelled')]},
        }
        leave_requests=request.env['hostel.leave.request'].sudo().search(domain)
        domain += searchbar_filters[filterby]['domain']
        filtered_requests=leave_requests.search(domain,order=order)
        return request.render('hostel_website.portal_my_leaves',{
                                     'leave_requests':filtered_requests,
                                     'page_name':'Leave Requests',
                                     'searchbar_sortings': searchbar_sortings,
                                     'default_url': '/my/leaves',
                                     'sortby': sortby,
                                     'searchbar_filters': OrderedDict(sorted(searchbar_filters.items())),
                                     'filterby': filterby
            })
