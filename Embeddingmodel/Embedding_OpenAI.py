from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)

result = embeding.embed_query("Wt is the Captial of Delhi ?")

print(str(result))


# For Documents Type ,We have some Changes

doc = [
    "What is the Capital of Delhi",
    "Who is King of Jungle",
    "What is Apple"
]

result = embeding.embed_documents(doc)  #embeding_query is for single line text and embeding_documents is for multiple Documents .
print(str(result))