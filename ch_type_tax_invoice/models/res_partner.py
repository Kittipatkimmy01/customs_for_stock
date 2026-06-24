from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    sale_journal_id = fields.Many2one('account.journal', string='Sales Journal',
                                      domain="[('type', '=', 'sale')]")
    purchase_journal_id = fields.Many2one('account.journal', string='Purchase Journal',
                                          domain="[('type', '=', 'purchase')]")
