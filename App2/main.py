import gradio as gr
from model import Prediction


with gr.Blocks() as demo:
    html = gr.HTML("<h1>Stock Market Prediction model</h1>")
    token = gr.Textbox(label="Token")
    date = gr.Textbox(label="Date (yyyy-mm-dd hh:mm:ss)")
    output = gr.Textbox(label="Prediction")
    greet_btn = gr.Button("Predict")
    greet_btn.click(fn=Prediction, inputs=[token , date], outputs=output)
demo.launch(share=True , debug=True)