import os
from langchain_community.llms import Ollama

llm = Ollama(model="qwen2.5:3b")
print(llm.invoke("i waant to open an company on data center name thecompany"))