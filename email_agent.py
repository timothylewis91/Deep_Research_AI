"""
email_agent.py

Sends the final report via email using Resend.

NOTES:
- The send_email tool here takes subject + html_body.
- We convert markdown -> basic HTML (minimal) so emails render nicely.
- You'll want to use a verified sender domain (not onboarding@resend.dev) in production.
"""

import os
from typing import Dict

import resend
from agents import Agent, function_tool

# function to convert the markdown to basic HTML
def _markdown_to_basic_html(md: str) -> str: # converts the markdown to basic HTML

    escaped = ( 
        md.replace("&", "&amp;") # ensure raw HTML inside markdown does not break the HTML
          .replace("<", "&lt;") # ensure raw HTML inside markdown does not break the HTML
          .replace(">", "&gt;") # ensure raw HTML inside markdown does not break the HTML
    )
    # Very basic formatting: newlines -> <br>
    html = escaped.replace("\n\n", "<br><br>").replace("\n", "<br>") # convert newlines to <br> tags        
    return f"<div style='font-family: Arial, sans-serif; line-height: 1.5'>{html}</div>" # return the HTML with a basic style


# function to send the email
@function_tool
def send_email(subject: str, html_body: str) -> Dict[str, str]: # sends the email
    """
    Tool: send one email via Resend.
    """
    resend.api_key = os.environ.get("RESEND_API_KEY") # set the API key

    if not resend.api_key:
        # Make failures explicit so debugging is easy.
        return {"status": "error", "message": "RESEND_API_KEY is missing"}

    # Get sender and recipient from environment variables
    sender_email = os.environ.get("SENDER_EMAIL", "onboarding@resend.dev")
    recipient_email = os.environ.get("RECIPIENT_EMAIL")
    
    if not recipient_email:
        return {"status": "error", "message": "RECIPIENT_EMAIL is missing in .env file"}

    response = resend.Emails.send({
        "from": sender_email,
        "to": [recipient_email],
        "subject": subject,
        "html": html_body,
    })

    return {"status": "success", "provider_response": str(response)}


INSTRUCTIONS = """
You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report in Markdown.

Steps:
1) Create a short, relevant subject line (max ~60 chars).
2) Convert the markdown into clean HTML.
3) Send exactly one email using the tool.

Return a short confirmation message after sending.
"""


def _make_subject(report_md: str) -> str:
    """
    Basic subject generator.
    You can improve this later by extracting the title from the markdown outline.
    """
    return "Deep Research Report"


email_agent = Agent(
    name="EmailAgent",
    instructions=INSTRUCTIONS,
    tools=[send_email],
    model="gpt-4o-mini",
)
