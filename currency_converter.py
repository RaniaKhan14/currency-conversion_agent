import os
import json
import requests
from typing import Annotated
from langchain_groq import ChatGroq
from langchain_core.tools import tool, InjectedToolArg
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
load_dotenv()

#tools
@tool
def get_conversion_factor(base_currency: str, target_currency: str):
    '''This tool will return the conversion factor between two currencies.'''
    api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
    if not api_key:
        raise ValueError("EXCHANGE_RATE_API_KEY environment variable not set")
    
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{base_currency}/{target_currency}"
    response = requests.get(url)
    data = response.json()
    return data

@tool
def convert(base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
    """
    Given a base currency value and a conversion rate, this tool will return the converted value.
    """
    return base_currency_value * conversion_rate

#llm and tool binding
llm = ChatGroq(model='llama-3.1-8b-instant')
llm_with_tools = llm.bind_tools([get_conversion_factor, convert])

#conversation
query = HumanMessage('What is the conversion factor between USD and INR , and based on that convert 10 usd to inr')
messages = [query]

ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

#process tool callss
conversion_rate = None   

for tool_call in ai_message.tool_calls:
    if tool_call['name'] == 'get_conversion_factor':
        tool_message1 = get_conversion_factor.invoke(tool_call)
        conversion_rate = json.loads(tool_message1.content)["conversion_rate"]
        messages.append(tool_message1)
    if tool_call['name'] == 'convert':
        tool_call['args']['conversion_rate'] = conversion_rate
        tool_message2 = convert.invoke(tool_call)
        messages.append(tool_message2)
#final ans
final_answer = llm_with_tools.invoke(messages).content
print(final_answer)