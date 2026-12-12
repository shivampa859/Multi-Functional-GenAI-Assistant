# Multi-Functional GenAI Assistant

A Streamlit-based application that brings four independent AI-powered
tools together in one interface:

1.  **Text Summarizer** --- summarizes text and supported documents.
2.  **Resume Screener** --- evaluates a resume against a supplied job
    description.
3.  **Image Captioning** --- analyses an uploaded image and generates a
    caption or description.
4.  **Auto Report Generator** --- analyses an independently uploaded
    dataset and creates a data analysis report with visualisations and
    AI-generated insights.

The Auto Report Generator is a separate dataset-analysis tool. It does
**not** generate reports by combining the outputs of the Text
Summarizer, Resume Screener, or Image Captioning tools.

## Features

### 1. Text Summarizer

Summarizes user-provided text or uploaded documents into a concise,
readable result.

-   Accepts PDF, DOCX, and TXT documents, as well as text input.
-   Offers Short, Medium, and Detailed summary types.
-   Supports Paragraph, Bullet Points, and Key Takeaways formats.
-   Supports a selectable output language.
-   Uses document processing and text chunking to handle longer content.
-   Provides a downloadable text summary.

**Input:** Plain text, PDF, DOCX, or TXT document.\
**Output:** A generated summary that can be downloaded as a TXT file.

### 2. Resume Screener

Compares an uploaded candidate resume with a job description supplied by
the user.

-   Accepts PDF and DOCX resumes.
-   Extracts resume text and candidate skills.
-   Compares the extracted skills with the requirements in the job
    description.
-   Identifies matching and missing skills.
-   Presents a skill-match percentage.
-   Uses Gemini to produce an assessment covering the candidate
    overview, skills, relevant experience, strengths, areas for
    improvement, and overall job match.
-   Provides a downloadable screening report.

**Input:** Resume (PDF or DOCX) and job description text.\
**Output:** Resume analysis, matched and missing skills, match
percentage, and a downloadable TXT report.

### 3. Image Captioning

Uses Gemini's image understanding capability to describe an uploaded
image.

-   Accepts JPG, JPEG, and PNG images.
-   Validates and loads the uploaded image.
-   Offers Short, Detailed, and Creative caption styles.
-   Can generate one selected caption style or generate captions in all
    available styles.
-   Displays the uploaded image and its dimensions.
-   Provides downloadable caption text.

**Input:** JPG, JPEG, or PNG image.\
**Output:** AI-generated image caption or descriptions in multiple
styles.

### 4. Auto Report Generator

Performs exploratory data analysis on a dataset uploaded specifically
for this tool and generates a standalone PDF report.

This module is independent of the other three tools. It analyses the
uploaded dataset; it does not collect or combine summaries, resume
assessments, or image captions.

-   Accepts CSV, XLSX, XLS, and ZIP files.
-   Extracts supported CSV and Excel datasets from ZIP archives.
-   Allows the user to select a dataset when a ZIP archive contains
    multiple supported files.
-   Analyses the dataset and prepares cleaned data for analysis.
-   Displays a dataset preview.
-   Reports dataset overview information, including row count, column
    count, and memory usage.
-   Performs missing-value, numerical, categorical, and correlation
    analysis.
-   Generates suitable data visualisations, including histograms, bar
    charts, box plots, and correlation charts where applicable.
-   Uses Gemini to generate insights from the dataset analysis.
-   Creates a downloadable PDF report containing the analysis, insights,
    and generated charts.

**Input:** CSV, XLSX, XLS, or ZIP archive containing supported
datasets.\
**Output:** Dataset analysis, visualisations, AI-generated data
insights, and a downloadable PDF report.

## How the Four Tools Fit Together

The four tools are separate options within the same Streamlit
application. Each tool has its own input, processing workflow, and
output.

``` text
                 Multi-Functional GenAI Assistant
                              |
                     Streamlit Application
                              |
              +---------------+---------------+
              |               |               |
              |               |               |
       Text Summarizer  Resume Screener  Image Captioning
              |               |               |
       Text / Document   Resume + Job       Image Upload
           Upload         Description            |
              |               |               |
       Document Text     Resume Parsing    Image Processing
        Processing            |               |
              |          Skill Extraction  Gemini Vision
       Gemini Summary        + Compare           |
              |               |          Generated Caption
       Summary Output    Screening Result        |
                              |                   |
                       Match Percentage       Caption Output


              +--------------------------------+
                              |
                       Auto Report Generator
                              |
                       Dataset Upload
                              |
                    CSV / Excel / ZIP Files
                              |
                      Dataset Processing
                              |
                    Exploratory Data Analysis
                              |
                 +------------+-------------+
                 |            |             |
             Statistics   Visualisations  Data Insights
                 |            |          (Gemini)
                 +------------+-------------+
                              |
                       PDF Report
```

**Important:** Auto Report Generator is its own workflow. It starts with
a dataset upload and produces a dataset analysis report. It is not the
final step of the other three tools.

## Technology Stack

  Area                     Technologies
  ------------------------ ---------------------------------
  Programming Language     Python
  User Interface           Streamlit
  Generative AI Model      Google Gemini
  LLM Integration          LangChain
  Embeddings               Google Generative AI Embeddings
  Vector Store Utilities   FAISS
  Data Analysis            Pandas, NumPy
  Data Visualisation       Matplotlib
  Image Processing         Pillow
  Document Processing      PyPDF, python-docx
  PDF Report Generation    ReportLab

## Project Structure

``` text
Multi-Functional-GenAI-Assistant/
|
|-- core/
|   |-- chains.py
|   |-- config.py
|   |-- llm.py
|   |-- prompt_manager.py
|
|-- data/
|   |-- processed/       # Generated charts and PDF reports
|   |-- uploads/         # Temporary uploaded files
|   |-- vector_db/       # Local vector-store data used by RAG utilities
|
|-- modules/
|   |-- image_captioning/
|   |   |-- caption_generator.py
|   |   |-- image_processor.py
|   |
|   |-- report_generator/
|   |   |-- chart_generator.py
|   |   |-- data_analyzer.py
|   |   |-- insight_generator.py
|   |   |-- pdf_generator.py
|   |
|   |-- resume_screener/
|   |   |-- resume_analyzer.py
|   |   |-- resume_parser.py
|   |   |-- skill_extractor.py
|   |
|   |-- text_summarizer/
|       |-- document_processor.py
|       |-- prompts.py
|       |-- summarizer.py
|
|-- pages/
|   |-- 1_Text_Summarizer.py
|   |-- 2_Resume_Screener.py
|   |-- 3_Image_Captioning.py
|   |-- 4_Auto_Report_Generator.py
|
|-- rag/
|   |-- document_loader.py
|   |-- embeddings.py
|   |-- rag_pipeline.py
|   |-- retriever.py
|   |-- text_splitter.py
|   |-- vector_store.py
|
|-- utils/
|   |-- docx_utils.py
|   |-- file_handler.py
|   |-- pdf_utils.py
|   |-- validators.py
|
|-- app.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

### Main Directories

-   **`core/`** --- Shared Gemini configuration, LLM initialisation,
    LangChain chain creation, and prompt definitions.
-   **`modules/`** --- Feature-specific processing logic for the four
    tools.
-   **`pages/`** --- Individual Streamlit pages for each tool.
-   **`rag/`** --- Reusable document loading, splitting, embedding,
    vector-store, and retrieval components.
-   **`utils/`** --- Shared file handling, validation, and PDF/DOCX
    utilities.
-   **`data/uploads/`** --- Runtime storage for uploaded files.
-   **`data/processed/`** --- Runtime storage for generated charts and
    PDF reports.
-   **`data/vector_db/`** --- Runtime storage location for vector-store
    data used by the RAG components.

The RAG components are supporting utilities in the codebase; the current
main application presents the four tools described above and does not
present a separate Document Q&A tool.

## Setup and Installation

### 1. Clone the repository

``` bash
git clone https://github.com/shivampa859/Multi-Functional-GenAI-Assistant.git
cd Multi-Functional-GenAI-Assistant
```

### 2. Create a virtual environment

**Windows**

``` bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file in the project root and configure your own
Google Gemini API key and application settings.

The application configuration reads these environment variable names:

  Variable              Description
  --------------------- ----------------------------------------------
  `GOOGLE_API_KEY`      Google Gemini API key
  `GEMINI_MODEL`        Gemini model identifier
  `EMBEDDING_MODEL`     Embedding model identifier for RAG utilities
  `TEMPERATURE`         LLM generation temperature
  `MAX_OUTPUT_TOKENS`   Maximum generated output tokens
  `CHUNK_SIZE`          Text chunk size
  `CHUNK_OVERLAP`       Overlap between text chunks
  `VECTOR_DB_PATH`      Local vector-store directory
  `UPLOAD_FOLDER`       Local uploaded-file directory
  `PROCESSED_FOLDER`    Local generated-output directory

Example `.env` format (replace placeholders with your own values):

``` env
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_gemini_model_name
EMBEDDING_MODEL=your_embedding_model_name
TEMPERATURE=0.3
MAX_OUTPUT_TOKENS=4096
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
VECTOR_DB_PATH=data/vector_db
UPLOAD_FOLDER=data/uploads
PROCESSED_FOLDER=data/processed
```

Never commit your real `.env` file or API credentials. Keep `.env`
excluded through `.gitignore`. If you publish an `.env.example`, it must
contain placeholder values only.

### 5. Run the application

``` bash
streamlit run app.py
```

Open the local URL printed by Streamlit in your browser.

## Runtime Data

The `data/` directories are used by the application while it runs:

-   `data/uploads/` stores files uploaded for processing.
-   `data/processed/` stores generated output files such as charts and
    PDF reports.
-   `data/vector_db/` is the configured location for local vector-store
    data used by the RAG components.

These directories can be kept in the repository with empty `.gitkeep`
files, while their runtime contents should normally be excluded from
Git.

## Security

-   Store API keys and credentials in your local `.env` file.
-   Do not hard-code secrets in Python files.
-   Do not commit `.env`, virtual environments, uploaded user documents,
    generated reports, or local vector-store contents.
-   If a credential is accidentally pushed to a public repository,
    revoke or rotate it; deleting it in a later commit does not make it
    safe again.

## Notes

-   AI-generated summaries, resume assessments, captions, and dataset
    insights should be reviewed before being relied on.
-   Resume match percentages are based on the application's extraction
    and comparison logic; they are not a definitive hiring decision.
-   The report generator's charts depend on the columns and data types
    present in the uploaded dataset.
-   The RAG directory contains reusable retrieval components; it is not
    described as a separate user-facing feature in the current four-tool
    interface.

## License

No license is currently specified. Add a `LICENSE` file if you want to
define permissions for using, modifying, and distributing this project.
