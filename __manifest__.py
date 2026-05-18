{
    'name': 'Mobile Mechanic Commission',
    'version': '18.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Mechanic Commission and Rental System',

    'depends': [
        'account',
        'sale',
        'stock',
        'contacts'
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/mechanic_views.xml',
        'views/invoice_views.xml',
    ],

    'installable': True,
    'application': True,
}
