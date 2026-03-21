from odoo import http
from odoo.http import request

class LibraryPortal(http.Controller):

    @http.route('/my/loans', type='http', auth='user', website=True)
    def my_loans(self, **kwargs):
        partner = request.env.user.partner_id
        loans = request.env['library.loan'].sudo().search([
            ('member_id', '=', partner.id)
        ])
        return request.render('library_management.portal_my_loans', {
            'loans': loans,
        })

    @http.route('/my/loans/renew/<int:loan_id>', type='http', auth='user', website=True)
    def renew_loan(self, loan_id, **kwargs):
        loan = request.env['library.loan'].sudo().browse(loan_id)
        if loan and loan.member_id == request.env.user.partner_id:
            if loan.state != 'overdue':
                loan.loan_date = loan.loan_date.replace(
                    month=loan.loan_date.month + 1 if loan.loan_date.month < 12 else 1,
                    year=loan.loan_date.year + (1 if loan.loan_date.month == 12 else 0)
                )
        return request.redirect('/my/loans')