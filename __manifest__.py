{
    'name': 'Hospital Management',
    'version': '1.0',
    'summary': 'Manage hospital patients and appointments',
    'category': 'Services',
    'depends': ['base'],

    'data': [
        'views/patient_views.xml',
        'security/ir.model.access.csv',
    ],

    'installable': True,
    'application': True,
}