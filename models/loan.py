from odoo import models, fields, api
from odoo.exceptions import ValidationError

class LibraryLoan(models.Model):
    _name = 'library.loan'
    _inherit = ['mail.thread']
    _description = 'Préstamo de biblioteca'

    book_id = fields.Many2one('library.book', string='Libro', required=True)
    member_id = fields.Many2one('res.partner', string='Socio', required=True,
                                domain="[('is_library_member', '=', True)]")
    loan_date = fields.Date(string='Fecha de préstamo', default=fields.Date.today, required=True)
    return_date = fields.Date(string='Fecha de devolución')
    state = fields.Selection([
        ('active', 'Activo'),
        ('returned', 'Devuelto'),
        ('overdue', 'Vencido'),
    ], string='Estado', default='active', required=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            book = self.env['library.book'].browse(vals.get('book_id'))
            if book.state != 'available':
                raise ValidationError('El libro no está disponible para préstamo.')
            member = self.env['res.partner'].browse(vals.get('member_id'))
            active_loans = self.search_count([
                ('member_id', '=', member.id),
                ('state', '=', 'active')
            ])
            if active_loans >= 5:
                raise ValidationError('El socio ya tiene 5 préstamos activos.')
            book.state = 'borrowed'
        return super().create(vals_list)

    def action_return(self):
        for loan in self:
            loan.state = 'returned'
            loan.return_date = fields.Date.today()
            loan.book_id.state = 'available'