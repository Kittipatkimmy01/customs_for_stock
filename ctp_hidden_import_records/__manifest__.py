{
    'name': 'Hidden Import Records',
    'version': '17.0.1.0.1',
    'category': 'Tools',
    'depends': ['base_import', 'web', 'stock'],
    'license': 'OPL-1',
    'author': 'Cybernetics+',
    'website': 'https://www.cybernetics.plus',
    "live_test_url": "https://www.cybernetics.plus",
    'description': """
        Hidden for button import records
    """,
    'data': [],
    'assets': {
        'web.assets_backend': [
            # 'ctp_hidden_import_records/static/src/import_records.js',
            'ctp_hidden_import_records/static/src/duplicate_view_tree.js',
            'ctp_hidden_import_records/static/src/duplicate_view_form.js',
        ],
    },
}