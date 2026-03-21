{
    'name': 'Library Management',
    'version': '1.0.0',
    'summary': 'Gestión de biblioteca: socios, libros y préstamos',
    'category': 'Services',
    'author': 'Tu Nombre',
    'depends': ['base', 'mail', 'contacts', 'point_of_sale', 'portal'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'data/sequences.xml',
        'views/res_partner_views.xml',
         'views/book_views.xml',
         'views/loan_views.xml',
         'views/portal_templates.xml',

    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}