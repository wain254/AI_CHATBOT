import openai  # Import the OpenAI library

openai.api_key = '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'
# Function to interact with GPT-4 model

def chat_with_gpt(prompt): # takes a string prompt as input
    response = openai.ChatCompletion.create(     # Call the OpenAI ChatCompletion API
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."}, # system message
            {"role": "user", "content": prompt} # user message
        ]
    ) # Call the OpenAI API to get a response

    return response.choices[0].message.content.strip() # return the content of the response

if __name__ == "__main__":
    while True:
        user_input = input("You: ") # Get user input
        if user_input.lower() in ['exit', 'quit']: # Exit condition
           
            break

        response = chat_with_gpt(user_input) # Get response from GPT-4
        print("chatbot:", response) # Print the response
       


       