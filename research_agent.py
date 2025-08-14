from langchain.agents import AgentExecutor, Tool, initialize_agent
from langchain_community.llms import Ollama
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import ChatPromptTemplate

llm_model = Ollama(model='llama3')

search_engine = DuckDuckGoSearchRun()

tools = [
    Tool(
        name= "Web Search",
        func = search_engine.run, 
        description = 'useful for finding latest info online'
    )
]

prompt = ChatPromptTemplate.from_template(
    """You are an AI research assistant. 
    Find and summarize info about: {topic}. 
    Use tools if needed."""
)

agent = initialize_agent(
    tools, llm_model,
    agent = 'structured-chat-zero-shot-react-description',
    verbose = True #implements step by step reasoning
)

topic = 'AWS CCP Salary in florida'
result = agent.invoke({'input':topic})
print(result['output'])