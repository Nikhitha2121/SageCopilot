
from fpdf import FPDF
from datetime import datetime
import os
import tempfile


def clean_text(value):
    return str(value).encode("latin-1", "replace").decode("latin-1")


def generate_pdf_report(question, sql_query, result, analysis, fig=None):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.add_page()
    pdf.set_font("Arial", "B", 20)
    pdf.cell(0, 12, "SageCopilot Report", new_x="LMARGIN", new_y="NEXT", align="C")

    pdf.set_font("Arial", "", 10)
    pdf.cell(
        0, 8,
        f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
        new_x="LMARGIN", new_y="NEXT", align="C"
    )
    pdf.ln(8)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "1. User Question", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 7, clean_text(question))
    pdf.ln(4)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "2. Generated SQL Query", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Courier", "", 9)
    pdf.multi_cell(0, 6, clean_text(sql_query))
    pdf.ln(4)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "3. Query Results", new_x="LMARGIN", new_y="NEXT")

    if result is not None and not result.empty:
        pdf.set_font("Arial", "", 9)

        for _, row in result.iterrows():
            row_text = " | ".join(
                f"{column}: {clean_text(value)}"
                for column, value in row.items()
            )
            pdf.multi_cell(0, 6, row_text)
            pdf.ln(1)
    else:
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 7, "No records found.")

    if fig is not None:
        try:
            pdf.add_page()
            pdf.set_font("Arial", "B", 14)
            pdf.cell(0, 10, "4. Data Visualization", new_x="LMARGIN", new_y="NEXT")

            with tempfile.NamedTemporaryFile(
                suffix=".png", delete=False
            ) as temp_file:
                chart_path = temp_file.name

            fig.write_image(chart_path, width=1200, height=700)

            pdf.image(
                chart_path,
                x=10,
                y=35,
                w=190
            )

            os.remove(chart_path)

        except Exception as error:
            pdf.set_font("Arial", "", 10)
            pdf.multi_cell(0, 7, f"Chart could not be added: {clean_text(error)}")

    pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "5. AI-Generated Analysis", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 7, clean_text(analysis))

    return bytes(pdf.output())
