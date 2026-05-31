from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.tools import create_retriever_tool
from langchain.agents import create_agent

load_dotenv()

emdeddings = OpenAIEmbeddings(model= 'text-embedding-3-large')
texts = [
    'I like Apples, and it is very healthy',
    'I belive apple is innovative',
    'Apples make very good computers',
    'I enjoy oranges',
    'I like lenovo thinkpads',
    'I think pears taste very good',
]
vactor_store = FAISS.from_texts(texts,emdeddings)
#print(vactor_store.similarity_search('Apples are my favourate fruit', k = 7))
print(vactor_store.similarity_search('Linus is thye best operating system', k = 7))

retriever = vactor_store.as_retriever(search_kwargs={'k':3})
retriver_tool = create_retriever_tool(retriever, name='kb_search',description='this is a simple retriver tool for getting relevant information')

agent = create_agent(
    model = 'gpt-4o-mini',
    tools = [retriver_tool],
    system_prompt = (
        "You are a helpful assistant. For questions about Macs, apples, or laptops, "
        "first call the kb_search tool to retrieve content about the query, maybe you have to call it multiple times, then respond to the user"
    )
)

result = agent.invoke({
    'messages': [{
        "role":"user",
        "content":'what do you think about Macs and apples?'
    }]
})

print(result['messages'][-1].content)
print(result)
