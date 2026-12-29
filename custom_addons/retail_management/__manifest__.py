{
    'name': 'Retail Management',
    'version': '20.0.1.0.0',
    'summary': 'Aplikasi retail kustom',
    'category': 'Sales',
    'license': 'LGPL-3',
    'depends': ['base','mail'],
    'data': [
        'security/groups.xml',
        'security/ir.access.csv',
        'views/retail_order_view.xml',
        'views/retail_product_view.xml',
        'views/retail_discount_view.xml',
        'views/retail_customer_view.xml',
    ],
    'application': True,
    'installable': True,
}
