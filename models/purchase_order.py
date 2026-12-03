# -*- coding: utf-8 -*-
from odoo import fields, models, api


class PurchaseOrder(models.Model):
	_inherit = 'purchase.order'
	
	approval_block_id = fields.Many2one('approval.block',string='Approval Block ID', compute='_compute_approval_block', store=True, readonly=False)
	
	@api.depends('amount_total')
	def _compute_approval_block(self):
		"""Computes appropriate approval block and selects it automatically"""
		for record in self:
			results = self.env['approval.block'].search([('amount','<',record.amount_total)])
			if results:
				maximum = max(results.mapped('amount'))
				record.approval_block_id = self.env['approval.block'].search([('amount','=',maximum)])
			else:
				record.approval_block_id = None