import requests
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, AIMessage, HumanMessage
load_dotenv()

model = init_chat_model(
    model = 'gpt-4o-mini',
    temperature = 0.1
)

for chunk in model.stream('Hello, tell me what is python'):
    print(chunk.text, end ='', flush= True)