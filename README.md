
# Multi-Functional GenAI Assistant

A Streamlit-based Generative AI application that combines four AI-powered tools into one platform: Text Summarization, Resume Screening, Image Caption Generation, and Automated Report Generation.

Built using Python, Google Gemini API, LangChain, and Retrieval-Augmented Generation (RAG), this project simplifies document processing, resume evaluation, image understanding, and automated data analysis.

## Features

### 1. Text Summarizer
- Summarize text and documents using Google Gemini.
- Supports PDF, DOCX, and TXT files.
- Three summary lengths: Short, Medium, and Detailed.
- Multiple output formats: Paragraphs, Bullet Points, and Key Takeaways.
- Supports multiple languages.
- Processes lengthy documents using text chunking.
- Displays document statistics.
- Download generated summaries as TXT files.

### 2. Resume Screener
- Upload resumes in PDF and DOCX formats.
- Enter a job description for comparison.
- Extract relevant skills from resumes.
- Identify matched and missing skills.
- Calculate skill-match percentage.
- Generate AI-powered resume assessments.
- Download screening results as TXT files.

### 3. Image Captioning
- Upload JPG, JPEG, and PNG images.
- Generate captions using Gemini vision capabilities.
- Three caption styles: Short, Detailed, and Creative.
- Generate multiple caption styles for the same image.
- Validate image format, size, and readability.
- Download generated captions as TXT files.

### 4. Auto Report Generator
- Upload CSV, XLSX, XLS, and ZIP files.
- Extract CSV and Excel datasets from ZIP archives.
- Select datasets when multiple files are available.
- Perform automated data cleaning.
- Generate statistical summaries and dataset insights.
- Analyse missing values, numerical and categorical columns.
- Generate visualisations:
  - Histograms
  - Bar Charts
  - Box Plots
  - Correlation Heatmaps
- Generate AI-powered insights and recommendations.
- Create downloadable PDF analysis reports.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Generative AI | Google Gemini API |
| LLM Framework | LangChain |
| Embeddings | Google Generative AI Embeddings |
| Vector Database | FAISS |
| Data Analysis | Pandas, NumPy |
| Data Visualisation | Matplotlib |
| Image Processing | Pillow |
| Document Processing | PyPDF, python-docx |
| PDF Generation | ReportLab |

## Project Structure

```text
Multi-Functional-GenAI-Assistant/
│
├── core/
│   ├── chains.py
│   ├── config.py
│   ├── llm.py
│   └── prompt_manager.py
│
├── data/
│   ├── processed/
│   ├── uploads/
│   └── vector_db/
│
├── modules/
│   ├── image_captioning/
│   │   ├── caption_generator.py
│   │   └── image_processor.py
│   │
│   ├── report_generator/
│   │   ├── chart_generator.py
│   │   ├── data_analyzer.py
│   │   ├── insight_generator.py
│   │   └── pdf_generator.py
│   │
│   ├── resume_screener/
│   │   ├── resume_analyzer.py
│   │   ├── resume_parser.py
│   │   └── skill_extractor.py
│   │
│   └── text_summarizer/
│       ├── document_processor.py
│       ├── prompts.py
│       └── summarizer.py
│
├── pages/
│   ├── 1_Text_Summarizer.py
│   ├── 2_Resume_Screener.py
│   ├── 3_Image_Captioning.py
│   └── 4_Auto_Report_Generator.py
│
├── rag/
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── rag_pipeline.py
│   ├── retriever.py
│   ├── text_splitter.py
│   └── vector_store.py
│
├── utils/
│   ├── docx_utils.py
│   ├── file_handler.py
│   ├── pdf_utils.py
│   └── validators.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shivampa859/Multi-Functional-GenAI-Assistant.git

cd Multi-Functional-GenAI-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own Google Gemini API key and configuration:

```env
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

**Important:** Never upload your actual `.env` file or API keys to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## Application Workflow

```text
                 Multi-Functional GenAI Assistant
                              |
                     Streamlit Application
                              |
             +----------------+----------------+
             |                |                |
       Text Summarizer  Resume Screener  Image Captioning
             |                |                |
        Document          Resume           Image
        Processing        Parsing          Processing
             |                |                |
             +----------------+----------------+
                              |
                     Auto Report Generator
                              |
                       Dataset Analysis
                              |
                     Charts and Insights
                              |
                         PDF Report
```

## RAG Architecture

The project also includes reusable RAG components for document processing and retrieval.

- Document Loading
- Text Splitting
- Embedding Generation
- FAISS Vector Storage
- Document Retrieval
- RAG Pipeline

These components are maintained separately from the four main Streamlit features.

## Key Highlights

- Four AI-powered tools in one Streamlit application.
- Modular and reusable Python architecture.
- Integration with Google Gemini API.
- Automated document and resume processing.
- AI-powered image caption generation.
- Automated data analysis and PDF reporting.
- Document embedding and vector retrieval components.
- Downloadable outputs.

## Security

- API credentials are stored in environment variables.
- Uploaded documents and generated outputs are stored locally.
- `.env` and runtime data should be excluded from Git.
- Never commit API keys, private documents, or generated sensitive data.

## Future Improvements

- Add OCR support for scanned documents.
- Expand RAG functionality with a dedicated document question-answering interface.
- Improve large-document processing.
- Add automated testing.
- Enhance error handling and input validation.
- Improve report customisation.

## License

No license has been added yet. A license can be included later to define how others may use, modify, and distribute this project.
