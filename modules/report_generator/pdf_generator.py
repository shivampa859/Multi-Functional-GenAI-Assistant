
import os
from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)

from core.config import PROCESSED_FOLDER, create_directories


def create_report_directory():
    create_directories()
    os.makedirs(PROCESSED_FOLDER, exist_ok=True)
    return PROCESSED_FOLDER


def format_value(value):
    if value is None:
        return "N/A"

    if isinstance(value, float):
        return f"{value:,.2f}"

    return str(value)


def create_table(data, column_widths=None):
    if not data:
        return Paragraph("No data available.", getSampleStyleSheet()["Normal"])

    table = Table(data, colWidths=column_widths, repeatRows=1)

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E2F3")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
        ])
    )

    return table


def dataframe_to_table(df, max_rows=15):
    if df is None or df.empty:
        return None

    display_df = df.head(max_rows).copy()

    data = [
        [str(column) for column in display_df.columns]
    ]

    for row in display_df.itertuples(index=False, name=None):
        data.append([format_value(value) for value in row])

    return create_table(data)


def add_section_title(story, title, styles):
    story.append(Paragraph(title, styles["Heading2"]))
    story.append(Spacer(1, 8))


def add_text_section(story, text, styles):
    if not text:
        return

    for paragraph_text in str(text).split("\n"):
        paragraph_text = paragraph_text.strip()

        if paragraph_text:
            story.append(
                Paragraph(paragraph_text, styles["BodyText"])
            )
            story.append(Spacer(1, 6))


def add_dataset_overview(story, overview, styles):
    add_section_title(story, "Dataset Overview", styles)

    overview_data = [
        ["Metric", "Value"],
        ["Total Rows", format_value(overview.get("total_rows"))],
        ["Total Columns", format_value(overview.get("total_columns"))],
        ["Memory Usage (MB)", format_value(overview.get("memory_usage_mb"))]
    ]

    story.append(create_table(overview_data))
    story.append(Spacer(1, 12))

    column_names = overview.get("column_names", [])

    if column_names:
        story.append(
            Paragraph(
                "Columns: " + ", ".join(map(str, column_names)),
                styles["BodyText"]
            )
        )
        story.append(Spacer(1, 12))


def add_statistical_analysis(story, statistics, styles):
    add_section_title(story, "Statistical Analysis", styles)

    sections = [
        ("Missing Value Analysis", "missing_values"),
        ("Numerical Statistics", "numerical_statistics"),
        ("Categorical Statistics", "categorical_statistics"),
        ("Correlation Analysis", "correlation")
    ]

    for title, key in sections:
        story.append(Paragraph(title, styles["Heading3"]))

        table = dataframe_to_table(statistics.get(key))

        if table:
            story.append(table)
        else:
            story.append(
                Paragraph("No data available.", styles["BodyText"])
            )

        story.append(Spacer(1, 12))


def add_generated_charts(story, charts, styles):
    if not charts:
        return

    add_section_title(story, "Data Visualizations", styles)

    for chart_name, chart_path in charts.items():
        if not chart_path or not os.path.isfile(chart_path):
            continue

        story.append(
            Paragraph(
                str(chart_name).replace("_", " ").title(),
                styles["Heading3"]
            )
        )

        story.append(
            Image(
                chart_path,
                width=6 * inch,
                height=3.5 * inch,
                kind="proportional"
            )
        )

        story.append(Spacer(1, 12))


def generate_pdf_report(
    dataset_overview,
    statistical_analysis,
    data_insights,
    charts=None,
    output_filename=None
):
    if not dataset_overview:
        raise ValueError("Dataset overview cannot be empty.")

    if statistical_analysis is None:
        raise ValueError("Statistical analysis cannot be empty.")

    if not data_insights:
        raise ValueError("Data insights cannot be empty.")

    output_dir = create_report_directory()

    if output_filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"data_analysis_report_{timestamp}.pdf"

    if Path(output_filename).name != output_filename:
        raise ValueError("Output filename must not contain directory paths.")

    if not output_filename.lower().endswith(".pdf"):
        output_filename += ".pdf"

    output_path = os.path.join(output_dir, output_filename)

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="ReportTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            fontSize=20,
            spaceAfter=20
        )
    )

    story = []

    story.append(
        Paragraph("Automated Data Analysis Report", styles["ReportTitle"])
    )

    story.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    add_dataset_overview(story, dataset_overview, styles)

    add_statistical_analysis(
        story,
        statistical_analysis,
        styles
    )

    story.append(PageBreak())

    add_section_title(story, "AI-Generated Insights", styles)
    add_text_section(story, data_insights, styles)

    add_generated_charts(story, charts, styles)

    document.build(story)

    return output_path
