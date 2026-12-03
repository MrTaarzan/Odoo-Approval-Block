# -*- coding: utf-8 -*-
{
	'name': 'Approval Block',
	'version': '20.0.1.0.0',
	'depends': ['base','purchase'],
	'summary': 'Add Approval Block fields to purchase orders',
	'author': 'Taarzan',
	'category': 'Purchase',
	'license': 'LGPL-3',
	'sequence': 3,
	'installable': True,
	'description': 'Automatically Add Approval Block fields to purchase orders based on total amount',
	'data': [
		'security/ir.access.csv',
		'data/approval_block_data.xml',
		'views/approval_block_views.xml',
		'views/purchase_order_views.xml',
	]
}