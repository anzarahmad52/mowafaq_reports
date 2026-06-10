# Copyright (c) 2026, Mowafaq Reports and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class TrackedDoctype(Document):

    def validate(self):
        self.set_module()

    def before_save(self):
        self.set_module()

    def set_module(self):
        if not self.doctype_name:
            self.module = ""
            return

        self.module = (
            frappe.db.get_value(
                "DocType",
                self.doctype_name,
                "module"
            )
            or ""
        )