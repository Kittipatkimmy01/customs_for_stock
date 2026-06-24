from odoo import models, fields


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    is_disable_float_round = fields.Boolean(config_parameter='mrp_disable_float_round_toconsumer.is_disable_float_round')
