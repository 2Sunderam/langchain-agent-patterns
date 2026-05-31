import base64
import requests
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
model = init_chat_model('gpt-4o-mini', temperature=0.1)

# Download image and encode to base64 to avoid OpenAI download blocks
headers = {'User-Agent': 'Mozilla/5.0'}
img_url = 'https://upload.wikimedia.org/wikipedia/commons/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg'
img_data = base64.b64encode(requests.get(img_url, headers=headers).content).decode('utf-8')

message = {
    'role': 'user',
    'content': [
        {'type': 'text', 'text': 'Describe the image given to you'}, 
        {
            'type': 'image_url',
            'image_url': {
                'url': f'data:image/jpeg;base64,{img_data}'
            }
        }
    ]
}

response = model.invoke([message])
print(response.content)
