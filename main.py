# pyrefly: ignore [missing-import]
from concurrent.futures import thread
from langchain_core.runnables import configurable
from langchain_core.runnables import config
from langgraph.types import Checkpointer
from langchain_core import messages
from dataclasses import dataclass
from langchain import agents
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
import requests
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
load_dotenv()

@dataclass
class Context:
    user_id: str

@dataclass
class Responseformat:
    summary: str
    temprature_celsius: float
    temprature_ferenhite: float
    humidity: float


from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime

@tool('get_wether', description='Return weather information from the city.', return_direct=False)
def get_wether(city:str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json()

@tool('locate_user', description='Look up a users city based on context')
def locate_user (runtime:ToolRuntime[Context]):
    match runtime.context.user_id:
        case 'VIE':
            return 'vienna'
        case 'BNG':
            return 'Bangladesh'
        case 'IND':
            return 'Delhi'
        case _:
            return 'Unknown'

model = init_chat_model('gpt-4o-mini', temperature=0.1)
Checkpointer = InMemorySaver()

agent = create_agent(
    model=model,
    tools=[get_wether, locate_user],
    context_schema=Context,
    checkpointer=Checkpointer,
    system_prompt='you are a helpful AI Agent, your job is to get the wether and tell the information in a very witty and playful manner to give a beautiful and witty answer',
    response_format = Responseformat
)

config = {'configurable' : {'thread_id': 1}}
response = agent.invoke({
    'messages':[
    {'role':'user','content':'where am I and what is the weather like there?'}
    ]
}, 
context=Context(user_id='IND'),
config = config
)

#print(response)
print(response['structured_response'])

response = agent.invoke({
    'messages':[
    {'role':'user','content':'and is this usual'}
    ]
}, 
context=Context(user_id='IND'),
config = config
)        

print(response['structured_response'])


