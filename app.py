from agent import generate_instruction
import gradio as gr

def handle_input(user_input, history):
    return generate_instruction(user_input)

gr.ChatInterface(
    fn=handle_input,
    title="🧠 Prompt Instruction Generator",
    description="Enter a request (e.g., generate an invoice prompt). The AI will return a structured instruction.",
    textbox=gr.Textbox(placeholder="Enter your request here...", lines=2),
    theme="soft"
).launch()