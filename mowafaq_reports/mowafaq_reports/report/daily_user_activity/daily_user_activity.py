import frappe


def execute(filters=None):

    filters = filters or {}

    # report_date = filters.get("report_date")
    date_range = filters.get("date_range") or []
    from_date = None
    to_date = None
    if len(date_range) >= 2:
        from_date = date_range[0]
        to_date = date_range[1]

    columns = [
        {
            "label": "Document Type",
            "fieldname": "doctype_name",
            "fieldtype": "Data",
            "width": 250
        }
    ]

    users = []

    settings = frappe.get_single("Activity Report Settings")

    for row in settings.working_users:
        if row.enabled:

            users.append({
                "email": row.user,
                "name": row.full_name or row.user
            })

            columns.append({
                "label": row.full_name or row.user,
                "fieldname": frappe.scrub(row.user),
                "fieldtype": "Data",
                "width": 140
            })

    data = []

    total_created = 0
    total_submitted = 0

    user_totals = {}
    doctype_totals = {}

    for dt in settings.tracked_doctypes:

        if not dt.enabled:
            continue

        doctype_name = dt.doctype_name

        row = {
            "doctype_name": doctype_name
        }

        doctype_created_total = 0

        for user in users:

            email = user["email"]

            try:

                created_count = frappe.db.count(
                    doctype_name,
                    {
                        "owner": email,
                        "creation": ["between", [
                            f"{from_date} 00:00:00",
                            f"{to_date} 23:59:59"
                        ]]
                    }
                )

                submitted_count = 0

                meta = frappe.get_meta(doctype_name)

                if meta.is_submittable:

                    submitted_count = frappe.db.count(
                        doctype_name,
                        {
                            "owner": email,
                            "docstatus": 1,
                            "creation": ["between", [
                                f"{from_date} 00:00:00",
                                f"{to_date} 23:59:59"
                            ]]
                        }
                    )

            except Exception:
                created_count = 0
                submitted_count = 0

            total_created += created_count
            total_submitted += submitted_count

            doctype_created_total += created_count

            user_totals[email] = (
                user_totals.get(email, 0)
                + created_count
            )

            row[frappe.scrub(email)] = (
                f"{created_count} / {submitted_count}"
            )

        doctype_totals[doctype_name] = doctype_created_total

        data.append(row)

    top_user = ""
    top_user_count = 0

    if user_totals:
        top_user_email = max(
            user_totals,
            key=user_totals.get
        )

        top_user_count = user_totals[top_user_email]

        top_user = (
            frappe.db.get_value(
                "User",
                top_user_email,
                "full_name"
            )
            or top_user_email
        )

    top_doctype = ""
    top_doctype_count = 0

    if doctype_totals:
        top_doctype = max(
            doctype_totals,
            key=doctype_totals.get
        )

        top_doctype_count = doctype_totals[top_doctype]

    active_users = len(
        [
            x for x in user_totals.values()
            if x > 0
        ]
    )

    summary = [
        {
            "label": "Created",
            "value": total_created,
            "indicator": "Blue"
        },
        {
            "label": "Submitted",
            "value": total_submitted,
            "indicator": "Green"
        },
        {
            "label": "Active Users",
            "value": active_users,
            "indicator": "Orange"
        },
        {
            "label": f"Top User: {top_user}",
            "value": top_user_count,
            "indicator": "Purple"
        },
        {
            "label": f"Top DocType: {top_doctype}",
            "value": top_doctype_count,
            "indicator": "Blue"
        }
    ]

    sorted_users = sorted(
        user_totals.items(),
        key=lambda x: x[1],
        reverse=True
    )

    chart = {
        "data": {
            "labels": [
                frappe.db.get_value(
                    "User",
                    email,
                    "full_name"
                ) or email
                for email, value in sorted_users
            ],
            "datasets": [
                {
                    "name": "Created Documents",
                    "values": [
                        value
                        for email, value in sorted_users
                    ]
                }
            ]
        },
        "type": "bar",
        "height": 350
    }

    return columns, data, None, chart, summary