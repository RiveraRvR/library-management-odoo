from odoo import models, fields, api
from datetime import date

class LibraryBook(models.Model):
    _name = 'library.book'  # Este es el nombre técnico de tu nueva tabla
    _description = 'Catálogo de Libros'

    # Campos básicos que pide la prueba
    name = fields.Char(string="Título del Libro", required=True)
    author = fields.Char(string="Autor", required=True)
    isbn = fields.Char(string="ISBN")
    published_date = fields.Date(string="Fecha de Publicación")
    
    # Campo para saber si está disponible o no (para los filtros que te piden)
    state = fields.Selection([
        ('available', 'Disponible'),
        ('borrowed', 'Prestado')
    ], string="Estado", default='available')

    # El cálculo de antigüedad que te pide el punto 3
    years_since_publication = fields.Integer(
        string="Años desde publicación", 
        compute="_compute_years"
    )

    @api.depends('published_date')
    def _compute_years(self):
        for record in self:
            if record.published_date:
                # Restamos el año actual menos el año de publicación
                record.years_since_publication = date.today().year - record.published_date.year
            else:
                record.years_since_publication = 0