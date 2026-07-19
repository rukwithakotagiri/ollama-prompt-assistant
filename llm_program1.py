##GEN AI with OLLAMA-LLAMA3.2 with dynamic prompt
import ollama
def stream_response(prompt):
    Convo = []
    Convo.append({"role": "user","content":prompt})
    stream_Chank=ollama.chat(
        model="llama3.2",
        messages=Convo,
        stream=True
    )
    response_data = ""
    for Data in stream_Chank:
        response_data +=Data["message"]["content"]
    Convo.append({"role": "assistant","content":response_data})
    return response_data

def get_prompt():
    prompt = input("Enter Your Prompt: ")
    print(type(prompt))
    return prompt

while True:
    User_prompt = get_prompt()
    if User_prompt.lower() == 'exit':
        print("Exiting the program.")
        break
    response = stream_response(User_prompt)
    print("Response:",response)
    