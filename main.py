# import gradio as gr
# import sys
# from agents.RouterAgent import RouterAgent
# from memory.memory import ConversationMemory

# # استرجاع employee_id و user_name
# if len(sys.argv) < 3:
#     print("Error: main.py needs employee_id and user_name arguments")
#     sys.exit(1)

# employee_id = int(sys.argv[1])
# user_name = sys.argv[2]

# # إنشاء الذاكرة لكل موظف
# memory = ConversationMemory(employee_id)

# def chat_fn(message, chat_history):
#     memory.add("user", message)
#     response = RouterAgent.handle(message, employee_id=employee_id, memory=memory)
#     memory.add("assistant", response)
#     return "", chat_history + [[message, response]]  # textbox سيتم مسحه بعد الإرسال

# with gr.Blocks() as demo:
#     gr.Markdown(f"## Welcome {user_name} to HR Assistant")
#     chatbox = gr.Chatbot()
#     message_input = gr.Textbox(placeholder="Ask HR Assistant...", lines=1)
#     submit_btn = gr.Button("Submit")

#     submit_btn.click(chat_fn, inputs=[message_input, chatbox], outputs=[message_input, chatbox])
#     message_input.submit(chat_fn, inputs=[message_input, chatbox], outputs=[message_input, chatbox])  # Enter to submit

# demo.launch(share=False, inbrowser=True)
