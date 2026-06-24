from odoo import models, api


class AccountMove(models.Model):
    _inherit = 'account.move'

    @api.depends('move_type')
    def _compute_journal_id(self):
        res = super()._compute_journal_id()
        if self.partner_id.purchase_journal_id:
            self.journal_id = self.partner_id.purchase_journal_id

        return res
