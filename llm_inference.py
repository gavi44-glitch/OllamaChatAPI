import ollama 

def response_generation(input_prompt : str, model : str = 'phi3'):

    try :
        response = ollama.chat(
            model = model,
            messages=[{"role" : "user", "content" : input_prompt}]
        )
        return response['message']['content']
    except Exception as e :
        return f"Error during generating response : {e}"
    
