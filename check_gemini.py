
import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

class Requirement(BaseModel):
    description: str
    status: Literal["confirmed", "unclear", "missing"]
    evidence: str | None

class AnalysisResult(BaseModel):
    requirements: list[Requirement]

response = client.models.generate_content(
    model=os.getenv("GEMINI_MODEL"),
    contents="""
Analyze the following client request:

I want to build a website for our college technical
fest called TechNova.

Students should be able to browse events and register
for them online. Some events are free, while others
might require payment.

We need an admin dashboard to manage everything.
Event coordinators should also have access, but not
to sensitive information.

Students must not be forced to create an account.

Maybe add QR codes for attendance and automatic
certificate generation if possible.

The website should handle a large number of students
without crashing.

The website must be ready by January 15, 2027,
although we haven't finalized the deadline yet.

Make the website modern and attractive. We have a
limited budget.

Identify confirmed, unclear and missing requirements.
Quote the exact original text as evidence.
Use null when evidence is absent.
Do not invent confirmed requirements.
""",
    config={
        "response_mime_type": "application/json",
        "response_schema": AnalysisResult
    }
)

result = AnalysisResult.model_validate_json(response.text)

print(result.model_dump_json(indent=2))
