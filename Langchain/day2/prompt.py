from pathlib import Path
from dotenv import load_dotenv
import streamlit as st    #Creates the web interface.
from langchain_groq import ChatGroq
from langchain_core.prompts import load_prompt

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

model = ChatGroq(
model="openai/gpt-oss-120b",
temperature=0.7
)

st.header('Reasearch Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template_path = Path(__file__).parent / "template.json"
template = load_prompt(str(template_path))



if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)