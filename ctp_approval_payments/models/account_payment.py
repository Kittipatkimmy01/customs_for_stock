from odoo import models, fields, api, _


class AccountPayment(models.Model):
    _inherit = "account.payment"

    state = fields.Selection(selection=[('draft', 'Draft'), ('to_approve', 'To Be Approve'),
                                        ('posted', 'Posted'), ('cancel', 'Cancelled')],
                             string='Status', required=True, readonly=True, copy=False, tracking=True,
                             default='draft')
    is_rd = fields.Boolean()

    def action_approved(self):
        self.action_post()
        self.update({
            'state': 'posted'
        })

    def action_submit_to(self):
        self.ensure_one()
        self.update({
            'state': 'to_approve'
        })

    def action_rejected(self):
        self.update({
            'state': 'draft'
        })
