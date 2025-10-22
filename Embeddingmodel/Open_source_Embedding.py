from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

result = embedding.embed_query("Wt is the Captial of Delhi ?")

print(str(result))


# For Documents Type ,We have some Changes

doc = [
    "What is the Capital of Delhi",
    "Who is King of Jungle",
    "What is Apple"
]

result = embedding.embed_documents(doc)  #embeding_query is for single line text and embeding_documents is for multiple Documents .
print(str(result))