from dataclasses import dataclass
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.agents.middleware import ModelRequest, ModelResponse, wrap_model_call
from langchain.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

basic_model = init_chat_model('gpt-4o-mini')
advanced_model = init_chat_model('gpt-4o')

@wrap_model_call
def dynamic_model(request: ModelRequest, handler) -> ModelResponse:
    message_count = len(request.state['messages'])
    if message_count > 3:
        model = advanced_model
    if message_count < 3: 
        model = basic_model

    request.model = model
    return handler(request)

agent = create_agent(
    model = 'gpt-4o-mini',
    middleware = [dynamic_model]
)

response = agent.invoke({
    'messages':[
        SystemMessage('You are a helpful assistant'),
        HumanMessage('What 1+1'),
        HumanMessage('What is the square root of 289'),
        HumanMessage('What is prime factorization of 289')
    ]
})

print(response['messages'][-1].content)
print(response['messages'][-1].response_metadata['model_name'])



    
    
