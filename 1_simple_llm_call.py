from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# simple one-line prompt
prompt = PromptTemplate.from_template("{question}")

model = ChatOllama(model="qwen3:0.6b", base_url="http://localhost:11434")
parser = StrOutputParser()

# chain: prompt -> model -> parser
chain = prompt | model | parser

# run it
result = chain.invoke({"question":"What is the capital of Peru?"})
print(result)