from rag_subfunctions.embeddings import embed_chunk, embed_query
from rag_subfunctions.index import read_document, index_chunks
from rag_subfunctions.retrieve import make_retrieve_context


def rag_tool_function(document, query):

    client = chromadb.PersistentClient(path="./chroma_langchain_db")
    vector_storage = client.create_collection(name = "rag_function_collection")
    #place where data get  saved locally

    data = read_document(document)
    for i, chunk in enumerate(index_chunks(data)):
        embedded_chunk = embed_chunk(chunk)
        vector_storage.add(documents = [chunk], embeddings = [embedded_chunk], ids = [i])
    result_store = {}    
    return make_retrieve_context(vector_storage, result_store, query)



