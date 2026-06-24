from odoo import models, fields, api


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    compute_quantity = fields.Float(compute='_compute_compute_quantity', string='Quantity FG')

    @api.depends('qty_producing')
    @api.onchange('qty_producing')
    def _compute_compute_quantity(self):
        for rec in self:
            if rec.product_qty and rec.qty_producing != 0:
                total = ((rec.product_qty - rec.qty_producing) / rec.product_qty) * 100
                rec.compute_quantity = total
            else:
                rec.compute_quantity = 0