
import streamlit as st

st.set_page_config(
    page_title="Multi-Functional GenAI Assistant",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Multi-Functional GenAI Assistant")

st.write(
    "Select one of the following AI tools to explore its capabilities "
    "and perform your task."
)

st.divider()

if "selected_tool" not in st.session_state:
    st.session_state["selected_tool"] = None


tools = [
    {
        "name": "Text Summarizer",
        "description": "Summarize lengthy text and documents into concise, meaningful summaries.",
        "capabilities": [
            "Summarize long text and documents",
            "Upload PDF, DOCX and TXT files",
            "Generate short and detailed summaries",
            "Extract key points and important information"
        ],
        "inputs": "PDF, DOCX, TXT and plain text",
        "page": "pages/1_Text_Summarizer.py"
    },
    {
        "name": "Resume Screener",
        "description": "Analyze resumes and evaluate candidate suitability against job descriptions.",
        "capabilities": [
            "Upload and process multiple resumes",
            "Extract candidate skills and experience",
            "Compare resumes with job descriptions",
            "Identify missing skills and requirements",
            "Generate candidate matching scores"
        ],
        "inputs": "PDF and DOCX resumes",
        "page": "pages/2_Resume_Screener.py"
    },
    {
        "name": "Image Captioning",
        "description": "Generate meaningful descriptions and identify important visual elements in images.",
        "capabilities": [
            "Upload images for AI analysis",
            "Generate descriptive image captions",
            "Identify objects and visual elements",
            "Generate detailed image descriptions"
        ],
        "inputs": "JPG, JPEG and PNG images",
        "page": "pages/3_Image_Captioning.py"
    },
    {
        "name": "Auto Report Generator",
        "description": "Analyze datasets and automatically generate reports with visualizations and AI-powered insights.",
        "capabilities": [
            "Upload CSV, Excel and ZIP datasets",
            "Perform exploratory data analysis",
            "Generate charts and visualizations",
            "Extract important business insights",
            "Generate downloadable PDF reports"
        ],
        "inputs": "CSV, Excel and ZIP files",
        "page": "pages/4_Auto_Report_Generator.py"
    }
]


st.subheader("Available AI Tools")


for start in range(0, len(tools), 2):

    columns = st.columns(2)

    for column, tool in zip(columns, tools[start:start + 2]):

        with column:

            with st.container(border=True):

                st.subheader(tool["name"])

                st.write(tool["description"])

                if st.button(
                    f"Explore {tool['name']}",
                    key=f"explore_{start}_{tool['name']}",
                    use_container_width=True
                ):
                    if st.session_state["selected_tool"] == tool["name"]:

                        st.session_state["selected_tool"] = None

                    else:

                        st.session_state["selected_tool"] = tool["name"]

                if st.session_state["selected_tool"] == tool["name"]:

                    st.divider()

                    st.write("Key Capabilities")

                    for capability in tool["capabilities"]:
                        st.write(f"- {capability}")

                    st.write(f"**Supported Inputs:** {tool['inputs']}")

                    if st.button(
                        f"Open {tool['name']}",
                        key=f"open_{tool['name']}",
                        use_container_width=True
                    ):

                        st.switch_page(tool["page"])


st.divider()

st.subheader("Explore the Tools")

selected_tool = st.session_state.get("selected_tool")

if selected_tool:

    st.write(f"Currently selected: **{selected_tool}**")

    if st.button("Open Selected Tool"):

        selected_page = next(
            tool["page"] for tool in tools
            if tool["name"] == selected_tool
        )

        st.switch_page(selected_page)

else:

    st.write("Select any tool above to view its capabilities.")
