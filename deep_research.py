"""
Gradio UI entry point for the Deep Research system.
"""

import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager

# Load environment variables from .env
load_dotenv(override=True)


async def run_research(query: str, depth: int, send_email: bool):
    """
    Runs the deep research process and yields progress updates.

    Args:
        query: User's research request
        depth: number of searches to run (search breadth)
        send_email: whether to email the report

    How streaming works:
    - ResearchManager.run(...) is an async generator that yields progress strings over time.
    - Each yield updates the Gradio output components live.
    """
    manager = ResearchManager(
        max_concurrency=5,
        search_timeout_s=45,
        retries=2,
    )

    progress_text = ""   # holds latest progress text
    final_report = ""    # holds the final markdown report when it arrives

    async for chunk in manager.run(query=query, max_searches=depth, send_email=send_email):
        # Heuristic:
        # - Many progress messages are short (status updates).
        # - The final report tends to be long markdown content.
        # So we treat "long content" as the final report.
        if len(chunk) > 800:
            final_report = chunk
        else:
            progress_text = chunk

        # Because our UI has TWO outputs (progress + final report),
        # we yield a tuple in the same order as outputs=[progress_md, report_md]
        yield progress_text, final_report


with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    # ---- Header ----
    gr.Markdown(
        "# 🔎 Deep Research\n"
        "Type a topic, choose depth, and run. Progress updates stream live while the report is generated."
    )

    # ---- Main input area ----
    with gr.Row():
        with gr.Column(scale=3):
            query_textbox = gr.Textbox(
                label="Research topic",
                placeholder="Example: Compare SendGrid, Resend, and Mailgun for startups",
                lines=3,
            )

            # Clickable examples to make the app feel more "product-like"
            gr.Examples(
                examples=[
                    ["Compare SendGrid vs Resend for a small SaaS startup (pricing, deliverability, DX)."],
                    ["Best free analytics stack for a nonprofit website (GA4 vs PostHog vs Plausible)."],
                    ["How to secure a React + Spring Boot API with JWT (best practices + pitfalls)."],
                ],
                inputs=query_textbox,
                label="Quick examples (click to fill)",
            )

        with gr.Column(scale=2):
            # "Advanced Options" keeps the UI clean
            with gr.Accordion("Advanced Options", open=False):
                depth_slider = gr.Slider(
                    minimum=3,
                    maximum=12,
                    value=6,
                    step=1,
                    label="Search depth (number of searches)",
                    info="Lower = faster/cheaper. Higher = more thorough.",
                )

                send_email_checkbox = gr.Checkbox(
                    value=True,
                    label="Send report via email",
                    info="Uncheck to skip sending the email (useful for testing).",
                )

            run_button = gr.Button("Run Research", variant="primary")

    # ---- Output area ----
    with gr.Row():
        with gr.Column(scale=1):  # spacer
            pass

        with gr.Column(scale=4):  # CENTER COLUMN
            progress_md = gr.Markdown(label="Progress")
            report_md = gr.Markdown(label="Final Report")

        with gr.Column(scale=1):  # spacer
            pass
    # ---- Event wiring ----
    # Button click runs the research
    run_button.click(
        fn=run_research,
        inputs=[query_textbox, depth_slider, send_email_checkbox],
        outputs=[progress_md, report_md],
    )

    # Press Enter in textbox also runs the research
    query_textbox.submit(
        fn=run_research,
        inputs=[query_textbox, depth_slider, send_email_checkbox],
        outputs=[progress_md, report_md],
    )

# Launch the UI
ui.launch(inbrowser=True)
