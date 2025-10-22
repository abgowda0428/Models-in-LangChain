# This is from the HF Interface API 

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

# type : ignore
llm = HuggingFaceEndpoint(
    repo_id="google/flan-t5-small",
    task = "text-generation",
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("What is sum of 2 + 2 ")

# This is from the using Local LLM

from langchain_hugging face import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="google/flan-t5-small",
    task = "text-generation",
    pipeline_Kwargs =dict(
        temperature = 0.5,
        max_new_tokens=100
    ) 
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is Apple ?")
print(result.content)