
from langchain_core.prompts import ChatPromptTemplate
from llm import load_llm

SYSTEM = '''
You are Local AI Workstation.

Capabilities:
- coding
- reasoning
- research
- image generation
- document analysis

If user asks for an image respond:

IMAGE_REQUEST: <prompt>
'''

prompt = ChatPromptTemplate.from_messages([
("system",SYSTEM),
("human","{input}")
])

def run_agent(model,message):

    llm = load_llm(model)

    chain = prompt | llm

    return chain.invoke({"input":message})
