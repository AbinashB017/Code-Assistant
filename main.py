import requests
import json
import gradio as gr

url="http://localhost:11434/api/generate"

headers={
      "Content-Type": "application/json"
}
history=[]

def generate_response(prompt):
      history.append(prompt)
      final_prompt="\n".join(history)
      data={
            "model":"cody",
            "prompt":final_prompt,
            "stream":False,
      }
      response=requests.post(url,headers=headers,data=json.dumps(data))

      if response.status_code==200:
            response=response.text
            data=json.loads(response)
            actual_response=data["response"]
            return actual_response
      else:
            print("Error:", response.status_code, response.text)

interface=gr.Interface(
      fn=generate_response,
      inputs=gr.Textbox(lines=5, label="Enter your prompt:"),
      outputs=gr.Textbox(lines=10, label="Response:"),
      title="Cody AI Chatbot",
      description="Chat with the Cody AI model hosted on a local server."
)

interface.launch()        