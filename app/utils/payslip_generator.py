from reportlab.lib.pagesizes import letter

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

import os


def generate_payslip(
    employee,
    payroll
):

    folder_path = "payslips"

    if not os.path.exists(folder_path):

        os.makedirs(folder_path)

    file_name = (
        f"{employee.employee_id}_{payroll.month}.pdf"
    )

    file_path = os.path.join(
        folder_path,
        file_name
    )

    doc = SimpleDocTemplate(
        file_path,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "<b>[ COMPANY LOGO ]</b>",
            styles['Title']
        )
    )

    elements.append(
        Spacer(1, 10)
    )

    elements.append(
        Paragraph(
            "<b>Company Payslip</b>",
            styles['Title']
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"<b>Employee:</b> {employee.name}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Employee ID:</b> {employee.employee_id}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Department:</b> {employee.department}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Month:</b> {payroll.month}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Working Days:</b> {payroll.working_days}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Present Days:</b> {payroll.present_days}",
            
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Leave Count:</b> {payroll.leave_count}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Late Marks:</b> {payroll.late_marks}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Overtime Hours:</b> {payroll.overtime_hours}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Deductions:</b> ₹{payroll.deductions}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Bonuses:</b> ₹{payroll.bonuses}",
            styles['BodyText']
        )
    )

    elements.append(
        Paragraph(
            f"<b>Final Salary:</b> ₹{payroll.final_salary}",
            styles['BodyText']
        )
    )

    doc.build(elements)

    return file_path