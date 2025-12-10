import os
from openai import OpenAI


# 1 - ACCESS API KEY

# For better security, you can set an environment variable and use os.environ.get("OPENAI_API_KEY")
# Get the value of the environment variable, use key to acces openai api
client = os.environ.get("OPENAI_API_KEY")

# 2 - INITIATE "CLIENT" VARIABLE WITH API KEY TO ACCESS OPENAI API

# Initialize the client with your API key
# The client automatically picks up the OPENAI_API_KEY environment variable
client = OpenAI()

#check to see if ai key is correct
#if client:
    #print(f"The secret key is: {client}")
#else:
    #print("The environment variable 'MY_SECRET_KEY' is not set.")


# 3 - DEFINE PROMPT TEMPLATE FUNCTION - This function will construct the prompt sent to the LLM. 

# It's where the prompt engineering happens. 
# Func take 2 args (input variables), text entered & style slected
# Func block includes try/except block:
# response = client.chat.completions.create() is a common line of code used in Python 
# to interact with a large language model (LLM) via an API, typically from providers 
# like OpenAI, Azure OpenAI, Perplexity, or Together.ai.
# client: This usually refers to an instantiated client object that handles the connection and
# authentication with the LLM provider's API. You would typically initialize this client with your 
# API key and other configurations
# .chat.completions: This specifies that you are using the "chat completions" endpoint of the API. 
# This endpoint is designed for conversational interactions, where you provide a list of messages 
# representing a conversation, and the model generates a response based on that context.
# .create(): This is the method call that sends your request to the LLM and initiates the generation 
# of a response.
# response = ...: The value returned by the .create() method is assigned to the response variable. 
# This response object contains the model's generated output, along with other metadata about the 
# request (e.g., model used, token usage, request ID).

# 4 GET USER INPUT & CALL THE PROMPT TEMPLATE FUNCTION code within if block





def generate_styled_text(text_to_convert, style):
    """
    Generates a new text in a specified style using the OpenAI API.
    """
    # This is the core prompt. It uses prompt engineering techniques like:
    # 1. Role definition: "You are a helpful assistant..."
    # 2. Clear instructions: "Rewrite the provided text..."
    # 3. Input variables: {text_to_convert}, {style}
    # 4. Desired format: The output should be only the new text.
    # prompt variable written as a F-Strings (Formatted String Literals)
    # For prompts that need to dynamically insert other variables or values before being 
    # presented to the user or an API, use f-strings
    # this prompt includes the {text_to_convert} & {style} variables.
    
    prompt = f"""
    You are a helpful assistant that is an expert in language tone and style.
    Your task is to rewrite the provided text into a new style.

    **Instructions:**
    1. Take the text provided by the user.
    2. Rewrite the text completely in the specified style.
    3. The output must contain ONLY the newly styled text. Do not include any extra commentary or labels.

    **Original Text:**
    "{text_to_convert}"

    **Desired Style:**
    "{style}"
    """

    try:
        # This is where the Python code interacts with the OpenAI API
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", # A capable and cost-effective model
            messages=[
                {"role": "system", "content": "You are a professional writing assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500, # Limits the length of the response
            temperature=0.7 # Controls the creativity of the output
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"An error occurred: {e}"
 
 # Special Variables
# When the Python interpreter reads a source file, it first defines a few special variables. 
# In this case, we care about the __name__ variable.
# If you are running your module (the source file) as the main program, e.g.
# the interpreter will assign the hard-coded string "__main__" to the __name__ variable, i.e.     
      
if __name__ == "__main__":
    print("--- AI Language Style Converter ---")
    user_text = input("Enter the text you want to convert: ")
    user_style = input("Enter the desired style (e.g., formal, casual, technical, poetic): ")

    if user_text and user_style:
        print("\nConverting text... Please wait.")
        converted_text = generate_styled_text(user_text, user_style)
        print("\n--- Converted Text ---")
        print(converted_text)
        print("------------------------")
    else:
        myString = "Please provide text and a style."
        print(myString)
              
              

              