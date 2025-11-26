# import streamlit as st
# from agents import Runner, Agent
# from utils.pdf_extractor import extract_text_from_pdf
# import os
# from dotenv import load_dotenv

# load_dotenv()

# st.set_page_config(page_title="Summarizer & Quiz Generator", page_icon="📚", layout="wide")

# st.title("📚 AI Text Summarizer & Quiz Generator")
# st.markdown("Upload a PDF or enter text to generate summaries and quiz questions powered by GPT-3.5!")

# if not os.getenv("OPENAI_API_KEY"):
#     st.error("⚠️ OPENAI_API_KEY not found! Please add it to your .env file")
#     st.stop()

# col1, col2 = st.columns([2, 1])

# with col1:
#     input_method = st.radio("📥 Choose input method:", ["Text Input", "PDF Upload"], horizontal=True)

# text_content = ""

# if input_method == "Text Input":
#     text_content = st.text_area(
#         "Enter your text here:", 
#         height=300, 
#         placeholder="Paste your text here...",
#         help="Enter the text you want to summarize or create quiz questions from"
#     )
# else:
#     uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
#     if uploaded_file:
#         with st.spinner("📄 Extracting text from PDF..."):
#             try:
#                 text_content = extract_text_from_pdf(uploaded_file)
#                 st.success(f"✅ PDF text extracted successfully! ({len(text_content)} characters)")
#                 with st.expander("👁️ View extracted text preview"):
#                     st.text(text_content[:1000] + "..." if len(text_content) > 1000 else text_content)
#             except Exception as e:
#                 st.error(f"❌ Error extracting PDF: {str(e)}")

# with col2:
#     st.markdown("### ⚙️ Settings")
#     action = st.radio("What would you like to do?", ["📝 Summarize", "❓ Generate Quiz"])
    
#     if "Quiz" in action:
#         num_questions = st.slider("Number of questions:", 3, 10, 5)
#     else:
#         num_questions = 5

# st.markdown("---")

# if st.button("🚀 Process", type="primary", use_container_width=True):
#     if not text_content or len(text_content.strip()) < 50:
#         st.warning("⚠️ Please provide at least 50 characters of text!")
#     else:
#         if "Summarize" in action:
#             prompt = f"""Please provide a clear and concise summary of the following text. 
# Focus on the main ideas and key points:

# {text_content}"""
#         else:
#             prompt = f"""Please generate {num_questions} multiple-choice quiz questions based on the following text.

# For each question:
# - Create a clear question
# - Provide 4 answer options (A, B, C, D)
# - Indicate the correct answer
# - Make questions that test understanding, not just memorization

# Text:
# {text_content}"""
        
#         with st.spinner(f"🤖 AI is working on your request..."):
#             try:
#                 result = Runner.run_sync(agent, prompt)
                
#                 st.success("✅ Done!")
#                 st.markdown("### 📋 Result:")
                
#                 if "Summarize" in action:
#                     st.info(result.final_output)
#                 else:
#                     st.markdown(result.final_output)
                    
#             except Exception as e:
#                 st.error(f"❌ Error: {str(e)}")
#                 st.info("💡 Make sure your OPENAI_API_KEY is valid and you have API credits")

# st.markdown("---")
# st.caption("Powered by OpenAI GPT-3.5-turbo and Streamlit")


















import streamlit as st
from agents import Runner, Agent
from utils.pdf_extractor import extract_text_from_pdf
from tools import summarize_text, generate_quiz

import os
from dotenv import load_dotenv

load_dotenv()

agent: Agent = Agent(
    name="Summarizer & Quiz Generator",
    instructions= "You are an expert educational assistant that helps users with two main tasks: 1. SUMMARIZATION: Create clear, concise summaries that capture the main ideas and key points 2. QUIZ GENERATION: Create engaging multiple-choice questions with 4 options and indicate the correct answer Always be helpful, accurate, and educational in your responses.",
    model="gpt-3.5-turbo",
    tools=[summarize_text, generate_quiz]
)


st.set_page_config(page_title="Summarizer & Quiz Generator", page_icon="📚", layout="wide")

st.title("📚 AI Text Summarizer & Quiz Generator")
st.markdown("Upload a PDF or enter text to generate summaries and quiz questions powered by GPT-3.5!")

if not os.getenv("OPENAI_API_KEY"):
    st.error("⚠️ OPENAI_API_KEY not found! Please add it to your .env file")
    st.stop()

col1, col2 = st.columns([2, 1])

with col1:
    input_method = st.radio("📥 Choose input method:", ["Text Input", "PDF Upload"], horizontal=True)

text_content = ""

if input_method == "Text Input":
    text_content = st.text_area(
        "Enter your text here:", 
        height=300, 
        placeholder="Paste your text here...",
        help="Enter the text you want to summarize or create quiz questions from"
    )
else:
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if uploaded_file:
        with st.spinner("📄 Extracting text from PDF..."):
            try:
                text_content = extract_text_from_pdf(uploaded_file)
                st.success(f"✅ PDF text extracted successfully! ({len(text_content)} characters)")
                with st.expander("👁️ View extracted text preview"):
                    st.text(text_content[:1000] + "..." if len(text_content) > 1000 else text_content)
            except Exception as e:
                st.error(f"❌ Error extracting PDF: {str(e)}")

with col2:
    st.markdown("### ⚙️ Settings")
    action = st.radio("What would you like to do?", ["📝 Summarize", "❓ Generate Quiz"])
    
    if "Quiz" in action:
        num_questions = st.slider("Number of questions:", 3, 10, 5)
    else:
        num_questions = 5

st.markdown("---")

if st.button("🚀 Process", type="primary", use_container_width=True):
    if not text_content or len(text_content.strip()) < 50:
        st.warning("⚠️ Please provide at least 50 characters of text!")
    else:
        if "Summarize" in action:
            prompt = f"""Please provide a clear and concise summary of the following text. 
Focus on the main ideas and key points:




{text_content}"""
        else:
            prompt = f"""Please generate {num_questions} multiple-choice quiz questions based on the following text.

For each question:
- Create a clear question
- Provide 4 answer options (A, B, C, D)
- Indicate the correct answer
- Make questions that test understanding, not just memorization

Text:
{text_content}"""

        
        with st.spinner(f"🤖 AI is working on your request..."):
            try:
                result = Runner.run_sync(agent, prompt)
                
                st.success("✅ Done!")
                st.markdown("### 📋 Result:")
                
                if "Summarize" in action:
                    st.info(result.final_output)
                else:
                    st.markdown(result.final_output)
                    
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("💡 Make sure your OPENAI_API_KEY is valid and you have API credits")

st.markdown("---")
st.caption("Powered by OpenAI GPT-3.5-turbo and Streamlit")