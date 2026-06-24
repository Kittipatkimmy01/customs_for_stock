from odoo import models
from odoo.http import request


class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'

    def session_info(self):
        res = super(IrHttp, self).session_info()
        user = self.env.user
        stock_user = user.has_group('stock.group_stock_user')
        stock_manager = user.has_group('stock.group_stock_manager')

        if stock_user:
            res['stock_access_user'] = stock_user
        if stock_manager:
            res['stock_access_admin'] = stock_manager

        return res
