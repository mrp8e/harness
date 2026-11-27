from embeddings import embed_query
#retrive vectors

#generate a prompt

#-> generation



def retrieve_context(collection, result_store, query: str):
    """Retrieve information to help answer a query."""

    query_embedding = embed_query(query)

    retrieved_docs = collection.query(
        query_embeddings = [query_embedding],
        n_results = 5,
        include= ["documents", "metadatas", "distances"]
    )

    docs = retrieved_docs["documents"][0]
    metadatas = retrieved_docs["metadatas"][0]
    distances = retrieved_docs["distances"][0]

    serialized =  "\n\n\n\n".join(
        f"Source: {md}\nContent: {doc}"                             
        for doc, md in zip(docs, metadatas)
    )
    result_store["docs"] = [
        {"metadata": m, "documents": d , "distance": dist}
        for d, m, dist in zip(docs, metadatas, distances)
    ]
    return serialized

   