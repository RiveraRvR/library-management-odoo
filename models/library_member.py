from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_library_member = fields.Boolean(string='Es socio de biblioteca')
    member_code = fields.Char(string='Código de socio', readonly=True, copy=False)
    membership_date = fields.Date(string='Fecha de alta')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('is_library_member') and not vals.get('member_code'):
                vals['member_code'] = self.env['ir.sequence'].next_by_code('library.member.sequence')
        return super().create(vals_list)

    def write(self, vals):
        if vals.get('is_library_member'):
            for record in self:
                if not record.member_code:
                    vals['member_code'] = self.env['ir.sequence'].next_by_code('library.member.sequence')
        return super().write(vals)