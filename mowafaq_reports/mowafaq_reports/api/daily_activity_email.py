import frappe
from frappe.utils import nowdate


def send_daily_activity_email():

    settings = frappe.get_single("Activity Report Settings")

    if not settings.send_daily_email:
        return

    report_date = nowdate()

    recipients = []

    for row in settings.email_recipients:
        if row.enabled and row.email:
            recipients.append(row.email)

    if not recipients:
        return

    total_created = 0
    total_submitted = 0

    user_totals = {}
    doctype_totals = {}

    active_users = 0

    for dt in settings.tracked_doctypes:

        if not dt.enabled:
            continue

        doctype_name = dt.doctype_name
        doctype_total = 0

        for user_row in settings.working_users:

            if not user_row.enabled:
                continue

            user_email = user_row.user

            try:

                created_count = frappe.db.count(
                    doctype_name,
                    {
                        "owner": user_email,
                        "creation": [
                            "between",
                            [
                                f"{report_date} 00:00:00",
                                f"{report_date} 23:59:59"
                            ]
                        ]
                    }
                )

                submitted_count = 0

                if frappe.get_meta(
                    doctype_name
                ).is_submittable:

                    submitted_count = frappe.db.count(
                        doctype_name,
                        {
                            "owner": user_email,
                            "docstatus": 1,
                            "creation": [
                                "between",
                                [
                                    f"{report_date} 00:00:00",
                                    f"{report_date} 23:59:59"
                                ]
                            ]
                        }
                    )

            except Exception:
                created_count = 0
                submitted_count = 0

            total_created += created_count
            total_submitted += submitted_count

            doctype_total += created_count

            user_totals[user_email] = (
                user_totals.get(user_email, 0)
                + created_count
            )

        doctype_totals[doctype_name] = doctype_total

    active_users = len(
        [
            x for x in user_totals.values()
            if x > 0
        ]
    )

    top_user = "-"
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

    top_doctype = "-"
    top_doctype_count = 0

    if doctype_totals:

        top_doctype = max(
            doctype_totals,
            key=doctype_totals.get
        )

        top_doctype_count = doctype_totals[top_doctype]

    message = f"""
    <h3>Daily User Activity Report</h3>

    <table border="1" cellpadding="8" cellspacing="0">
        <tr>
            <td><b>Date</b></td>
            <td>{report_date}</td>
        </tr>
        <tr>
            <td><b>Created</b></td>
            <td>{total_created}</td>
        </tr>
        <tr>
            <td><b>Submitted</b></td>
            <td>{total_submitted}</td>
        </tr>
        <tr>
            <td><b>Active Users</b></td>
            <td>{active_users}</td>
        </tr>
        <tr>
            <td><b>Top User</b></td>
            <td>{top_user} ({top_user_count})</td>
        </tr>
        <tr>
            <td><b>Top DocType</b></td>
            <td>{top_doctype} ({top_doctype_count})</td>
        </tr>
    </table>
    """

    frappe.sendmail(
        recipients=recipients,
        subject=f"Daily User Activity Report - {report_date}",
        message=message
    )