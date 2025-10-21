# Anthropic API

from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='claude-3-5-sonnet-20241022')

result = model.invoke("What is Chat-GPT ?")

print(result.content)

# Google API

from langchain-google-genai import google-generativeai
from dotenv import load_dotenv

load_dotenv()

model = GoogleGenrativeAI(model='Gemini-5-Pro',Temperature = '1.5')

result = model.invoke("What is DSA,Can you explain me in detail ?")

print(result.content)