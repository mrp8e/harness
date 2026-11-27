#here we will handle the embeddings stuff by creating a function that will tkae in the query then define the embeddings function and then generate the result throught the embed content function from the genai api

#we will presumably also define a similar file in the future for the model though this might also be done in an agent creation file well see 
from google import genai


client = genai.Client()


def embed_input(input):
    embed_model = "gemini-embedding-2"
    return client.models.embed_content(model = embed_model, contents = input).embeddings[0].values

def embed_chunk(input):
    return embed_input(f" title: none | text: {input}")

def embed_query(input):
    return embed_input(f"task: search result | query: {input}")