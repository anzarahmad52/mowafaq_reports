import frappe
from frappe.utils import nowdate

from openpyxl import Workbook
from io import BytesIO


def build_excel_file(
    report_date,
    total_created,
    total_submitted,
    active_users,
    top_user,
    top_user_count,
    top_doctype,
    top_doctype_count,
    user_summary_rows,
    doctype_summary_rows,
    user_totals,
    user_names,
    detailed_matrix,
    monthly_activity_matrix,
):

    wb = Workbook()

    ws1 = wb.active
    ws1.title = "Executive Summary"

    ws1.append(["Metric", "Value"])
    ws1.append(["Report Date", report_date])
    ws1.append(["Created", total_created])
    ws1.append(["Submitted", total_submitted])
    ws1.append(["Active Users", active_users])
    ws1.append(["Top User", f"{top_user} ({top_user_count})"])
    ws1.append(["Top DocType", f"{top_doctype} ({top_doctype_count})"])

    ws2 = wb.create_sheet("User Activity")

    ws2.append(["User", "Created Documents"])

    for row in user_summary_rows:

        ws2.append([row["user"], row["created"]])

    ws3 = wb.create_sheet("DocType Activity")

    ws3.append(["DocType", "Created Documents"])

    for row in doctype_summary_rows:

        ws3.append([row["doctype"], row["created"]])

    output = BytesIO()
    ws4 = wb.create_sheet("Detailed Matrix")

    matrix_headers = ["DocType"]

    for email in user_totals.keys():

        matrix_headers.append(
            user_names.get(email, email)
        )

    matrix_headers.append("Total")

    ws4.append(matrix_headers)

    for matrix_row in detailed_matrix:

        row_data = [
            matrix_row["doctype"]
        ]

        for email in user_totals.keys():

            row_data.append(
                matrix_row.get(email, 0)
            )

        row_data.append(
            matrix_row["total"]
        )

        ws4.append(row_data)
    from datetime import datetime

    ws5 = wb.create_sheet("Monthly Activity")

    month_name = datetime.strptime(
        report_date,
        "%Y-%m-%d"
    ).strftime("%B %Y")

    ws5.append(
        [f"{month_name} Activity Matrix"]
    )

    ws5.append([])

    from datetime import datetime

    current_day = datetime.strptime(
        report_date,
        "%Y-%m-%d"
    ).day

    monthly_headers = [
        "Name"
    ]

    for day in range(
        1,
        current_day + 1
    ):

        monthly_headers.append(
            day
        )

    monthly_headers.append(
        "Total"
    )

    ws5.append(monthly_headers)

    for user_name, day_data in monthly_activity_matrix.items():

        row = [user_name]

        total = 0

        for day in range(
            1,
            current_day + 1
        ):

            value = day_data.get(
                day,
                0
            )

            row.append(
                value
            )

            total += value
        row.append(total)

        ws5.append(row)

    wb.save(output)

    return output.getvalue()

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
    user_names = {}
    doctype_totals = {}
    user_summary_rows = []
    doctype_summary_rows = []
    detailed_matrix = []
    monthly_activity_matrix = {}

    active_users = 0

    for dt in settings.tracked_doctypes:

        if not dt.enabled:
            continue

        doctype_name = dt.doctype_name
        doctype_total = 0

        matrix_row = {
            "doctype": doctype_name
        }

        for user_row in settings.working_users:

            if not user_row.enabled:
                continue

            user_email = user_row.user

            full_name = (
                frappe.db.get_value(
                    "User",
                    user_email,
                    "full_name"
                )
                or user_email
            )

            user_names[
                user_email
            ] = full_name

            if full_name not in monthly_activity_matrix:

                monthly_activity_matrix[full_name] = {}
                

            try:

                from frappe.utils import get_first_day

                month_start = get_first_day(
                    report_date
                )

                created_docs = frappe.get_all(
                    doctype_name,
                    filters={
                        "owner": user_email,
                        "creation": [
                            "between",
                            [
                                f"{month_start} 00:00:00",
                                f"{report_date} 23:59:59",
                            ],
                        ],
                    },
                    fields=["creation"],
                    limit_page_length=0,
                )

                created_count = 0

                for doc in created_docs:

                    day_no = doc.creation.day

                    monthly_activity_matrix[
                        full_name
                    ][day_no] = (
                        monthly_activity_matrix[
                            full_name
                        ].get(day_no, 0)
                        + 1
                    )

                    if (
                        doc.creation.date().isoformat()
                        == report_date
                    ):

                        created_count += 1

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
                                    f"{report_date} 23:59:59",
                                ],
                            ],
                        },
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

            matrix_row[user_email] = created_count

        matrix_row["total"] = doctype_total

        detailed_matrix.append(matrix_row)

        doctype_totals[doctype_name] = doctype_total

    for email, count in sorted(
        user_totals.items(),
        key=lambda x: x[1],
        reverse=True,
    ):

        user_summary_rows.append(
            {
                "email": email,
                "user": (
                    frappe.db.get_value(
                        "User",
                        email,
                        "full_name",
                    )
                    or email
                ),
                "created": count,
            }
        )

    for dt_name, count in sorted(
        doctype_totals.items(),
        key=lambda x: x[1],
        reverse=True,
    ):

        doctype_summary_rows.append(
            {
                "doctype": dt_name,
                "created": count,
            }
        )

    active_users = len([x for x in user_totals.values() if x > 0])

    top_user = "-"
    top_user_count = 0

    if user_totals:

        top_user_email = max(user_totals, key=user_totals.get)

        top_user_count = user_totals[top_user_email]

        top_user = (
            frappe.db.get_value("User", top_user_email, "full_name") or top_user_email
        )

    top_doctype = "-"
    top_doctype_count = 0

    if doctype_totals:

        top_doctype = max(doctype_totals, key=doctype_totals.get)

        top_doctype_count = doctype_totals[top_doctype]
    user_table = ""
    
    # print("\n===== USER TOTALS =====")
    # print(user_totals)

    # print("\n===== USER NAMES =====")
    # print(user_names)

    # print("\n===== DETAILED MATRIX =====")

    # for row in detailed_matrix:
    #     print(row)

    # print("=========================\n")
    excel_file = build_excel_file(
        report_date,
        total_created,
        total_submitted,
        active_users,
        top_user,
        top_user_count,
        top_doctype,
        top_doctype_count,
        user_summary_rows,
        doctype_summary_rows,
        user_totals,
        user_names,
        detailed_matrix,
        monthly_activity_matrix,
    )

    for row in user_summary_rows:
        user_table += f"""
        <tr>
            <td>{row['user']}</td>
            <td align="center">
                {row['created']}
            </td>
        </tr>
        """

    doctype_table = ""

    for row in doctype_summary_rows:

        doctype_table += f"""
        <tr>
            <td>{row['doctype']}</td>
            <td align="center">
                {row['created']}
            </td>
        </tr>
        """

    matrix_header = """
    <tr style="
        background:#7030A0;
        color:white;
        font-weight:bold;
    ">
        <th>DocType</th>
    """

    for email in user_totals.keys():

        matrix_header += f"""
        <th>
            {user_names.get(email, email)}
        </th>
        """

    matrix_header += """
        <th>Total</th>
    </tr>
    """

    matrix_table = ""

    for matrix_row in detailed_matrix:

        matrix_table += """
        <tr>
        """

        matrix_table += f"""
            <td>{matrix_row['doctype']}</td>
        """

        for email in user_totals.keys():

            matrix_table += f"""
            <td align="center">
                {matrix_row.get(email, 0)}
            </td>
            """

        matrix_table += f"""
            <td align="center">
                <b>{matrix_row['total']}</b>
            </td>
        """

        matrix_table += """
        </tr>
        """
    from datetime import datetime

    current_day = datetime.strptime(
        report_date,
        "%Y-%m-%d"
    ).day

    month_name = datetime.strptime(
        report_date,
        "%Y-%m-%d"
    ).strftime("%B %Y")

    monthly_header = """
    <tr style="
        background:#1F4E78;
        color:white;
        font-weight:bold;
    ">
        <th>Name</th>
    """

    for day in range(
        1,
        current_day + 1
    ):

        monthly_header += f"""
        <th>{day}</th>
        """

    monthly_header += """
        <th>Total</th>
    </tr>
    """

    monthly_table = ""

    for user_name, day_data in monthly_activity_matrix.items():

        monthly_table += """
        <tr>
        """

        monthly_table += f"""
        <td>{user_name}</td>
        """

        total = 0

        for day in range(
            1,
            current_day + 1
        ):

            value = day_data.get(
                day,
                0
            )

            total += value

            monthly_table += f"""
            <td align="center">
                {value}
            </td>
            """

        monthly_table += f"""
        <td align="center">
            <b>{total}</b>
        </td>
        """

        monthly_table += """
        </tr>
        """

    message = f"""
    
<html>
<body style="font-family:Segoe UI, Arial, sans-serif;background:#f4f6f9;padding:20px;">

<h2 style="color:#1F4E78;margin-bottom:5px;">
 Daily User Activity Dashboard
</h2>

<p style="font-size:14px;color:#666;">
Report Date: <b>{report_date}</b>
</p>

<table width="100%" cellspacing="10" cellpadding="0">
<tr>

<td width="20%" style="
background:#4472C4;
color:white;
padding:15px;
border-radius:8px;
text-align:center;">
<div style="font-size:13px;">Created</div>
<div style="font-size:28px;font-weight:bold;">
{total_created}
</div>
</td>

<td width="20%" style="
background:#70AD47;
color:white;
padding:15px;
border-radius:8px;
text-align:center;">
<div style="font-size:13px;">Submitted</div>
<div style="font-size:28px;font-weight:bold;">
{total_submitted}
</div>
</td>

<td width="20%" style="
background:#ED7D31;
color:white;
padding:15px;
border-radius:8px;
text-align:center;">
<div style="font-size:13px;">Active Users</div>
<div style="font-size:28px;font-weight:bold;">
{active_users}
</div>
</td>

<td width="20%" style="
background:#7030A0;
color:white;
padding:15px;
border-radius:8px;
text-align:center;">
<div style="font-size:13px;">Top User</div>
<div style="font-size:18px;font-weight:bold;">
{top_user}
</div>
<div>
{top_user_count}
</div>
</td>

<td width="20%" style="
background:#5B9BD5;
color:white;
padding:15px;
border-radius:8px;
text-align:center;">
<div style="font-size:13px;">Top DocType</div>
<div style="font-size:18px;font-weight:bold;">
{top_doctype}
</div>
<div>
{top_doctype_count}
</div>
</td>

</tr>
</table>

<br>

<table width="100%" border="1"
style="
border-collapse:collapse;
background:white;
">

<tr style="background:#D9EAD3;">
<th colspan="2" style="padding:10px;">
Executive Summary
</th>
</tr>

<tr>
<td style="padding:8px;"><b>Total Documents Created</b></td>
<td style="padding:8px;">{total_created}</td>
</tr>

<tr>
<td style="padding:8px;"><b>Total Documents Submitted</b></td>
<td style="padding:8px;">{total_submitted}</td>
</tr>

<tr>
<td style="padding:8px;"><b>Active Users</b></td>
<td style="padding:8px;">{active_users}</td>
</tr>

<tr>
<td style="padding:8px;"><b>Top Performing User</b></td>
<td style="padding:8px;">{top_user} ({top_user_count})</td>
</tr>

<tr>
<td style="padding:8px;"><b>Most Active Business Process</b></td>
<td style="padding:8px;">{top_doctype} ({top_doctype_count})</td>
</tr>

</table>

<br>

<h3>Management Insights</h3>

<ul>
<li>Total business transactions created: <b>{total_created}</b></li>
<li>Total submitted transactions: <b>{total_submitted}</b></li>
<li>System active users: <b>{active_users}</b></li>
<li>Highest activity recorded by: <b>{top_user}</b></li>
<li>Most frequently used process: <b>{top_doctype}</b></li>
</ul>

<br>
<h3>User Activity Summary</h3>

<table
border="1"
width="100%"
style="border-collapse:collapse;">

<tr style="background:#D9EAD3;">
    <th>User</th>
    <th>Created Documents</th>
</tr>

{user_table}

</table>

<br><br>

<h3 style="
background:#1F4E78;
color:white;
padding:10px;
margin-bottom:0;
border-radius:4px;">
{month_name} Activity Matrix
</h3>

<table
border="1"
width="100%"
style="border-collapse:collapse;">

{monthly_header}

{monthly_table}

</table>

<br>

<h3>DocType Activity Summary</h3>

<table
border="1"
width="100%"
style="border-collapse:collapse;">

<tr style="background:#D9EAD3;">
    <th>DocType</th>
    <th>Created Documents</th>
</tr>

{doctype_table}

</table>
</table>

<br><br>

<h3 style="
background:#7030A0;
color:white;
padding:10px;
margin-bottom:0;
border-radius:4px;">
Detailed Activity Matrix
</h3>

<table
border="1"
width="100%"
style="border-collapse:collapse;">

{matrix_header}

{matrix_table}

</table>

<br>

<p>
Regards,<br>
<b>Mowafaq Reports</b><br>
ERP Reporting System
</p>

</body>
</html>
"""

    frappe.sendmail(
        recipients=recipients,
        subject=(
            getattr(settings, "email_subject", None)
            or f"Daily User Activity Report - {report_date}"
        ),
        message=message,
        attachments=[
            {
                "fname": (f"Daily_User_Activity_" f"{report_date}.xlsx"),
                "fcontent": excel_file,
            }
        ],
    )
