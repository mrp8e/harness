from google import genai
from tools.retrieve import make_retrieve_context
from toolcalls import tool1_call
from config import system_prompt
import json
#make chunk + query into prompt

#feed prompt into the llm 

client = genai.Client()

#get the answer


tools = []
#create tooling call loop 

#create def that is a api call to the llm and returns custom structure with toolcall list attribute 
def call_llm(message, model):
    return client.interactions.create(
        model = model,
        store = False,
        input = message,
        tools = tools, # hier das tool declaratin dict

    )


    return answer
    #here we make the api call and parse the response

        #make a api call then get returnmessage pslit it up so that we have a seperate list with toolingcalls then check if list is empty if so return the message if not run through toolcalls in list and append resullts to message and give back to llm and then figure out how to be more token efficient


def agent_loop(query, running_limit):
    
    message_history = [{"type": "user_input", "content": [{"type": "text", "text": query}]}]

    for i in range(running_limit):
        interaction = call_llm(message_history, "gemini-3.8-flash")

        functions_calls = [s for s in interaction.steps if s.type == "function_call"]
        if not functions_calls:
            return interaction.output_text

        for step in interaction.steps:
            message_history.append(step.model_dump())
    
        for call in functions_calls:
            try:
                result = tool_functions[call.name](**call.arguments) # hier das tool execution dict

            except Exception as e:
                result = f"Error: {e}"
            message_history.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,
                "result": [{"type": "text", "text": json.dumps(result)}],
            })
    
        
            
    return "Runtime limit exceeded"
