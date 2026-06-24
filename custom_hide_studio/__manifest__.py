# -*- coding: utf-8 -*-
{
    'name': 'Custom Hide Studio Button (JS)',
    'version': '17.0.1.1',
    'summary': 'Hides the Odoo Studio button via JavaScript.',
    'description': "This module hides the Odoo Studio icon using JavaScript to avoid server-side loading issues.",
    'category': 'Administration/Settings',
    'author': 'Your Name',
    'depends': ['web'],
    'assets': {
        'web.assets_backend': [
            'custom_hide_studio/static/src/js/hide_studio.js',
        ],
    },
    'data': [
        'security/groups.xml',
    ],
    'installable': True,
    'application': False,
}