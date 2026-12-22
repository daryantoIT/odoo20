{
    'name': 'Sales Distribution',
    'version': '20.0.1.0.0',
    'summary': 'Aplikasi Sales Distribution',
    'category': 'Sales',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/dist_purchase_order.xml',
    ],
    'application': True,
    'installable': True,
}
