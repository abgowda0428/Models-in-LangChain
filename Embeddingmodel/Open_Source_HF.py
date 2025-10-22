from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = HuggingFaceEndpointEmbeddings(
     repo_id='sentence-transformers/all-MiniLM-L6-v2'
)

query = 'What is Capital of Delhi ?'

result = embedding.embed_query(query)

print(str(result))