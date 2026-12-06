{
    'name': 'Location de Matériel',
    'version': '1.0',
    'summary': 'Gestion des locations de matériel informatique',
    'author': 'Inovtech',
    'depends': ['base', 'contacts', 'product'],
    'data': [
        'security/ir.access.csv',
        'views/equipement_views.xml',
    ],
    'installable': True,
    'application': True,
}