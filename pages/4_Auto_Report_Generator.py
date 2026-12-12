import os
import shutil
import streamlit as st

from utils.file_handler import save_dataset, delete_uploaded_file

from modules.report_generator.data_analyzer import (
    analyze_dataset,
    extract_zip_dataset
)

from modules.report_generator.chart_generator import generate_all_charts
from modules.report_generator.insight_generator import generate_complete_report_insights
from modules.report_generator.pdf_generator import generate_pdf_report


st.title("Auto Report Generator")

st.write(
    "Upload a CSV, Excel, or ZIP file to perform automated data analysis, "
    "generate visualizations, and create an AI-powered PDF report."
)


uploaded_file = st.file_uploader(
    "Upload your dataset or ZIP file",
    type=["csv", "xlsx", "xls", "zip"]
)


if uploaded_file is not None:

    st.write(f"Uploaded Dataset: {uploaded_file.name}")

    if st.button(
        "Analyze Dataset and Generate Report",
        type="primary"
    ):

        file_path = None
        temp_dir = None
        chart_paths = {}

        try:

            with st.spinner("Preparing dataset..."):

                if uploaded_file.name.lower().endswith(".zip"):

                    dataset_files, temp_dir = extract_zip_dataset(
                        uploaded_file
                    )

                    if len(dataset_files) == 1:

                        selected_file = dataset_files[0]

                    else:

                        st.write(
                            f"Found {len(dataset_files)} datasets "
                            "inside the ZIP file."
                        )

                        selected_file = st.selectbox(
                            "Select the dataset you want to analyze",
                            dataset_files,
                            format_func=lambda path: os.path.relpath(
                                path, temp_dir
                            ),
                            key="zip_dataset_selection"
                        )

                else:

                    file_path = save_dataset(uploaded_file)
                    selected_file = file_path

            with st.spinner("Analyzing dataset..."):

                analysis_results = analyze_dataset(selected_file)

                cleaned_df = analysis_results["cleaned_data"]
                overview = analysis_results["dataset_overview"]
                statistics = analysis_results["statistical_analysis"]

            st.subheader("Dataset Preview")

            st.dataframe(
                cleaned_df.head(10),
                use_container_width=True
            )

            st.subheader("Dataset Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Rows",
                f"{overview['total_rows']:,}"
            )

            col2.metric(
                "Total Columns",
                overview["total_columns"]
            )

            col3.metric(
                "Memory Usage",
                f"{overview['memory_usage_mb']} MB"
            )

            st.subheader("Statistical Analysis")

            st.write("Missing Value Analysis")
            st.dataframe(statistics["missing_values"])

            st.write("Numerical Statistics")
            st.dataframe(statistics["numerical_statistics"])

            st.write("Categorical Statistics")
            st.dataframe(statistics["categorical_statistics"])

            st.write("Correlation Analysis")
            st.dataframe(statistics["correlation"])

            with st.spinner("Generating data visualizations..."):

                chart_paths = generate_all_charts(cleaned_df)

            st.subheader("Data Visualizations")

            for chart_name, chart_path in chart_paths.items():

                if os.path.exists(chart_path):

                    st.write(
                        chart_name.replace("_", " ").title()
                    )

                    st.image(
                        chart_path,
                        use_container_width=True
                    )

            with st.spinner("Generating AI insights with Gemini..."):

                insight_results = generate_complete_report_insights(
                    analysis_results
                )

            st.subheader("AI-Generated Insights")

            st.write(insight_results["data_insights"])

            with st.spinner("Creating PDF report..."):

                pdf_path = generate_pdf_report(
                    dataset_overview=overview,
                    statistical_analysis=statistics,
                    data_insights=insight_results["data_insights"],
                    charts=chart_paths
                )

            st.success(
                "Your analysis report has been generated successfully."
            )

            with open(pdf_path, "rb") as pdf_file:

                st.download_button(
                    label="Download PDF Report",
                    data=pdf_file.read(),
                    file_name=os.path.basename(pdf_path),
                    mime="application/pdf"
                )

        except Exception as error:

            st.error(
                f"Unable to generate report: {error}"
            )

        finally:

            if file_path and os.path.exists(file_path):
                delete_uploaded_file(file_path)

            if temp_dir and os.path.exists(temp_dir):
                shutil.rmtree(temp_dir, ignore_errors=True)
