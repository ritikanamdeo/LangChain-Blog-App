import validators
import streamlit as st
from langchain.prompts import PromptTemplate
from langchain.chains.summarize import load_summarize_chain
from langchain_groq import ChatGroq
from youtube_transcript_api import YouTubeTranscriptApi
from bs4 import BeautifulSoup
import requests
from langchain.docstore.document import Document

# -----------------------
# Streamlit Setup
# -----------------------
st.set_page_config(page_title="LangChain: Blog & Caption Generator", page_icon="🦜")
st.title("🦜 LangChain: Blog & Caption Generator")
st.subheader("Summarize content, generate blog, captions, and translations!")

# -----------------------
# Sidebar: API Key
# -----------------------
with st.sidebar:
    groq_api_key = st.text_input("Groq API Key", type="password", value="")

# -----------------------
# User Input
# -----------------------
url = st.text_input("Enter YouTube or Website URL")
generate_captions = st.checkbox("Generate Social Captions", value=True)
target_language = st.selectbox(
    "Translate blog to (optional):",
    options=["None", "Spanish", "French", "German", "Hindi", "Chinese","Tamil","Telugu"]
)

# -----------------------
# Load LLM
# -----------------------
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=groq_api_key
)

# -----------------------
# Helper Functions
# -----------------------
def fetch_youtube_transcript(url):
    video_id = url.split("v=")[-1].split("&")[0]
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.fetch(video_id, languages=['en'])
        transcript = " ".join([snippet.text for snippet in transcript_list])
        return transcript
    except Exception as e:
        return f"Error fetching transcript: {e}"

def fetch_website_text(url):
    res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(res.text, "html.parser")
    for script in soup(["script", "style"]):
        script.extract()
    return soup.get_text(separator="\n")

def generate_blog(summary_text):
    prompt = f"""
    Using the following summary, write a detailed, engaging, and SEO-friendly blog:
    
    Summary:
    {summary_text}
    
    Blog:
    """
    return llm.invoke(prompt)

def generate_social_captions(summary_text):
    prompt = f"Create catchy social media captions for Twitter, Instagram, and LinkedIn based on the following text:\n\n{summary_text}"
    return llm.invoke(prompt)

def translate_blog(blog_text, language):
    if language.lower() == "none":
        return blog_text
    prompt = f"""
    Translate the following blog into {language} while keeping it engaging and SEO-friendly:
    
    Blog:
    {blog_text}
    """
    return llm.invoke(prompt)

# -----------------------
# Main Processing
# -----------------------
if st.button("Generate Blog"):
    if not groq_api_key.strip() or not url.strip():
        st.error("Please provide both API Key and URL")
    elif not validators.url(url):
        st.error("Please enter a valid URL")
    else:
        try:
            with st.spinner("Processing..."):
                
                # Load content
                if "youtube.com" in url:
                    raw_text = fetch_youtube_transcript(url)
                else:
                    raw_text = fetch_website_text(url)
                
                # Wrap text in Document
                docs = [Document(page_content=raw_text)]
                
                # Summarization
                prompt_template = """
                Provide a concise and well-written summary of the following content in 300 words:
                Content: {text}
                """
                prompt = PromptTemplate(template=prompt_template, input_variables=["text"])
                chain = load_summarize_chain(llm, chain_type="stuff", prompt=prompt)
                summary = chain.run(docs)
                
                st.subheader("Summary")
                st.success(summary)
                
                # Blog generation
                st.subheader("Generated Blog")
                blog_output = generate_blog(summary)
                st.success(blog_output)
                
                # Translation
                if target_language.lower() != "none":
                    st.subheader(f"Translated Blog ({target_language})")
                    translated_blog = translate_blog(blog_output, target_language)
                    st.success(translated_blog)
                
                # Social captions
                if generate_captions:
                    st.subheader("Social Captions")
                    captions = generate_social_captions(summary)
                    st.write(captions)
        
        except Exception as e:
            st.exception(f"Error: {e}")
