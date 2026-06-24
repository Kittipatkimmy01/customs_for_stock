from odoo import models, fields, api


class StockMove(models.Model):
    _inherit = 'stock.move'

    compute_quantity = fields.Float(compute='_compute_compute_quantity', string='Consume component')

    @api.depends('quantity')
    @api.onchange('quantity')
    def _compute_compute_quantity(self):
        for rec in self:
            if rec.product_uom_qty and rec.quantity != 0:
                total = ((rec.product_uom_qty - rec.quantity) / rec.product_uom_qty) * 100
                rec.compute_quantity = total
            else:
                rec.compute_quantity = 0