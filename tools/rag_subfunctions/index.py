from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered

def read_document(path) -> str:
    converter = PdfConverter(
        artifact_dict = create_model_dict()
    )
    rendered = converter(path)
    text, metadata, images = text_from_rendered(rendered)
    return text

def compute_overlap(data, index):
     startindex = index
     seps = ["\n\n", "\n" , "." , ",", " "]
     
     while index >= startindex - 500:
        diff = startindex - index
        k = 0
        if diff > 150:
            k = 1 + (diff - 150) // 50

        for sep in seps[:k]:
            if data.startswith(sep, index) or index == startindex - 500:
                return index +1
            else:
                continue
        index -= 1

# seps in order double line break , line break , dot , comma , space
#wont work because 1. bad code with all repeat code in elif, alternative only set seps in elifs
def index_chunks(data):
    
    chunk_list = []
    index = 0
    start = 0
    last_end = 0
    
   
    while index < len(data):
        seps = ["\n\n", "\n" , "." , ",", " "]
        cur_length = index - start 
        k = 0
        if cur_length > 900:
            k = 1 + (cur_length -900) // 100   
                
        for sep in seps[:k]:
            if data.startswith(sep, index) or cur_length > 1500:
                chunk = data[start:index+1]
                start = compute_overlap(data, index)
                chunk_list.append(chunk)
                last_end = index+1
                break

            else:             
                continue
        

        index +=1

    if last_end < len(data):
        chunk = data[start:]
        chunk_list.append(chunk)


    return chunk_list






