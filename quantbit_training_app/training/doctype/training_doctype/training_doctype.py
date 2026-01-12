# Copyright (c) 2026, Sanket Lohar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class TrainingDoctype(Document): 
	# def before_save(self):
	# 	if self.status == 'complete':
	# 		frappe.msgprint('form is complete')
	# 	else:
	# 		frappe.msgprint('form is pending')

	# def before_submit(self):
		# if self.training_name =='sanket':
		# 	frappe.msgprint('hiii sanket')
		# else:
		# 	frappe.msgprint('hiiii')

	
		# frappe.msgprint(f"Hello {self.training_name}")

# def before_save(self):
# 	task = frappe.get_last_doc('sanket', filters={"training-name": self.training_name})
# 		if self.training_name == get_last_doc
# 			frappe.msgprint("name is alredy exit")
# 		else:
# 	f		rappe.msgprint("welcome")





	
