# -*- coding: utf-8 -*-
from odoo import fields, models


class ApprovalBlock(models.Model):
	"""Approval Block for Purchase Order"""
	_name = 'approval.block'
	_description = 'Approval Block'
	
	name = fields.Char(string='Name', required=True)
	amount = fields.Float(string='Maximum Amount', required=True)
	purchase_order_ids = fields.One2many('purchase.order','approval_block_id',string='Purchase Order ID')