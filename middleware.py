from langchain.agents import middleware
from dataclasses import dataclass
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import ModelRequest, ModelResponse, dynamic_prompt

load_dotenv()

@dataclass
class Context:
    user_role: str

@dynamic_prompt
def user_role_prompt(request: ModelRequest[Context]) -> str:
    user_role = request.runtime.context.user_role

    base_promt = 'you are a helpful and very concise assistant'
    match user_role:
        case 'expert':
            return f'{base_promt} and since you are expert so answer very detailed answers'
        case 'beginner':
            return f'{base_promt} and since you are beginner so answer very basic answers with simple words'
        case 'child':
            return f'{base_promt} and since you are child so answer very simple and short answers with simple words'
        case _:
            return base_promt

agent = create_agent(
    model ='gpt-4o-mini',
    middleware = [user_role_prompt],
    context_schema = Context
)

result = agent.invoke({
    'messages': [
        {
            'role':'user',
            'content':'Explain PCA'
        }
    ]
},context = Context(user_role='child'))
print(result)
    

