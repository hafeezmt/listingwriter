import gradio as gr

from config import LANGUAGES, MODEL, PROPERTY_TYPES, TONES
from examples import EXAMPLES, EXAMPLE_LABELS
from handlers import clear_all, export_posts, generate, recent_history
from llm import OllamaUnavailable, check_model
from theme import CSS, theme


def build_demo():
    with gr.Blocks(title="ListingWriter") as demo:
        gr.HTML(
            """
            <div id="hero">
              <h1>🏠 ListingWriter</h1>
              <p>Type the property details once. Get a full listing, a WhatsApp
              message and an Instagram caption, ready to post.</p>
              <div class="chips">
                <span class="gold">Runs on your computer</span>
                <span>Open-source AI</span>
                <span>English, Pidgin + Hausa</span>
                <span>No data leaves your device</span>
              </div>
            </div>
            """
        )

        with gr.Row(equal_height=False):
            with gr.Column(scale=5):
                gr.Markdown("### 1. Property details", elem_classes=["step-title"])
                with gr.Group(elem_classes=["card"]):
                    prop_type = gr.Dropdown(
                        PROPERTY_TYPES,
                        value="Flat / Apartment", label="Property type",
                    )
                    location = gr.Textbox(
                        label="Location",
                        placeholder="e.g. Pantami, Gombe",
                        info="Town and area of the property",
                    )
                    price = gr.Textbox(
                        label="Price",
                        placeholder="e.g. ₦1,500,000 per year",
                        info="Naira amount, or shorthand like 1.5m",
                    )
                    with gr.Row():
                        bedrooms = gr.Number(label="Bedrooms", value=3, precision=0)
                        bathrooms = gr.Number(label="Bathrooms", value=2, precision=0)
                    features = gr.Textbox(
                        label="Features",
                        lines=3,
                        placeholder="e.g. tiled floors, borehole, 24hr light, "
                                    "fenced, ample parking, close to the road",
                        info="Comma separated; the model will not invent more",
                    )

                gr.Markdown("### 2. Style and contact", elem_classes=["step-title"])
                with gr.Group(elem_classes=["card"]):
                    with gr.Row():
                        tone = gr.Dropdown(TONES,
                                           value="Professional", label="Tone")
                        language = gr.Dropdown(LANGUAGES,
                                               value="English", label="Language")
                    with gr.Row():
                        agent_name = gr.Textbox(
                            label="Agent name (optional)",
                            info="Shown in each post",
                        )
                        phone = gr.Textbox(
                            label="Phone / WhatsApp (optional)",
                            info="Added after the agent name",
                        )

                btn = gr.Button("✨ Generate listing", variant="primary",
                                elem_id="go-btn")
                clear_btn = gr.Button("Clear results", elem_id="clear-btn")

                with gr.Column(elem_id="examples-wrap"):
                    gr.Markdown("**Try an example (click to fill the form)**")
                    _form = [prop_type, location, price, bedrooms, bathrooms,
                             features, tone, language, agent_name, phone]
                    with gr.Row():
                        for label, row in zip(EXAMPLE_LABELS, EXAMPLES):
                            example_btn = gr.Button(label, size="sm")
                            example_btn.click(
                                lambda values=row: values, outputs=_form
                            )

            with gr.Column(scale=6):
                gr.Markdown("### 3. Your posts", elem_classes=["step-title"])
                with gr.Group(elem_classes=["out-card", "full"]):
                    out_full = gr.Textbox(label="📄 Full listing", lines=11,
                                          buttons=["copy"],
                                          placeholder="Your full listing will appear here...")
                with gr.Group(elem_classes=["out-card", "wa"]):
                    out_wa = gr.Textbox(label="💬 WhatsApp message", lines=5,
                                        buttons=["copy"],
                                        placeholder="Your WhatsApp message will appear here...")
                with gr.Group(elem_classes=["out-card", "ig"]):
                    out_ig = gr.Textbox(label="📸 Instagram caption", lines=5,
                                        buttons=["copy"],
                                        placeholder="Your Instagram caption will appear here...")
                with gr.Accordion("Recent listings", open=False):
                    history_view = gr.Dataframe(
                        headers=["When (UTC)", "Listing"],
                        interactive=False, wrap=True,
                    )
                    refresh_btn = gr.Button("Refresh history", size="sm")
                download_btn = gr.DownloadButton("⬇️ Download posts")

        gr.HTML(
            '<div id="footer-note">Built for the Hacktoberfest Open-Source AI '
            'Challenge · Powered by Gemma and Ollama · Review each post before you share it</div>'
        )

        btn.click(
            generate,
            inputs=[prop_type, location, price, bedrooms, bathrooms,
                    features, tone, language, agent_name, phone],
            outputs=[out_full, out_wa, out_ig],
        )
        clear_btn.click(clear_all, outputs=[out_full, out_wa, out_ig])
        download_btn.click(export_posts,
                           inputs=[out_full, out_wa, out_ig],
                           outputs=download_btn)
        refresh_btn.click(recent_history, outputs=history_view)
        demo.load(recent_history, outputs=history_view)
    return demo


def main():
    try:
        if not check_model():
            print(f"warning: {MODEL} is not available; run: ollama pull {MODEL}")
    except OllamaUnavailable as e:
        print(f"warning: could not reach Ollama ({e}); is 'ollama serve' running?")

    build_demo().launch(theme=theme, css=CSS)


if __name__ == "__main__":
    main()
