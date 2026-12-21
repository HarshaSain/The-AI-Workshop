from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from pathlib import Path
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader = TextLoader('cricket.txt', encoding='utf-8')

docs1 = loader.load()

print(type(docs1))

print(len(docs1))

# print(docs1[0].page_content)

# print(docs1[0].metadata)

# chain = prompt | model | parser

# print(chain.invoke({'poem':docs1[0].page_content}))

#pdfLoader
loader = PyPDFLoader('GenAI.pdf')

docs2 = loader.load()

print(len(docs2))

print(docs2[0].page_content)
# print(docs2[0].metadata)

#webLoader
prompt3 = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)
url = 'https://www.amazon.in/Blue-Heaven-Pomegranate-Strawberry-Multipurpose/dp/B0DKT86FGH'
loader = WebBaseLoader(url)

docs3 = loader.load()

chain = prompt3 | model | parser

print(chain.invoke({'question':'What is the prodcut that we are talking about?', 'text':docs3[0].page_content}))