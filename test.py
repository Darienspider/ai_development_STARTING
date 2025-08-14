from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
import json 


executed = True
template = """Question: {question}

Answer: Let's think step by step.

Return the final answer as a python dictionary with the key being the question asked and the answer being the value. You do not need to tell me that the response is in json format
"""

prompt = ChatPromptTemplate.from_template(template)

model = OllamaLLM(model="llama3")

chain = prompt | model

# while executed:
# user_question = input('enter question:')
user_question = ' describe algebra to me'
response = chain.invoke({"question": f"{user_question}?"})
print(response)
test = json.loads(response)
print(test)