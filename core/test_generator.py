import os
import json
import openai
from dotenv import load_dotenv
from core.prompt_builder import build_prompt

load_dotenv()

# We will use the client-based approach for better handling of different providers
def get_client():
    api_key = os.getenv("GROQ_API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = None
    
    if os.getenv("GROQ_API_KEY"):
        base_url = "https://api.groq.com/openai/v1"
        
    if not api_key:
        return None
        
    return openai.OpenAI(
        api_key=api_key,
        base_url=base_url
    )

def generate_mock_test_cases(user_story: str) -> list:
    import time
    time.sleep(1.0)
    return [
        {
            "Test ID": "TC001",
            "Scenario": "User Search - Valid Input",
            "Steps": "1. Enter valid city\n2. Select valid dates\n3. Click Search",
            "Expected Result": "Hotels listed with prices",
            "Test Type": "Positive",
            "Risk": "High",
            "Priority": "P0",
            "Automation Suitable": "Yes"
        },
        {
            "Test ID": "TC002",
            "Scenario": "User Search - Past Dates",
            "Steps": "1. Select check-in date in the past\n2. Click Search",
            "Expected Result": "Error message: Dates cannot be in the past",
            "Test Type": "Negative",
            "Risk": "Medium",
            "Priority": "P1",
            "Automation Suitable": "Yes"
        }
    ]

def generate_test_cases(user_story: str, model: str = "llama-3.3-70b-versatile", mock_mode: bool = False) -> list:
    """
    Calls Groq (or OpenAI) API to generate test cases.
    Default model is Llama 3.3 70B which is excellent and free on Groq.
    """
    if mock_mode:
        return generate_mock_test_cases(user_story)

    client = get_client()
    if not client:
        raise ValueError("API Key not found. Please set GROQ_API_KEY in .env")

    messages = build_prompt(user_story)

    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=2000
        )
        
        content = response.choices[0].message.content.strip()
        
        # Cleanup markdown
        if content.startswith("```json"):
            content = content.replace("```json", "").replace("```", "")
        elif content.startswith("```"):
            content = content.replace("```", "")
            
        test_cases = json.loads(content)
        return test_cases

    except json.JSONDecodeError:
        raise Exception(f"Failed to parse AI response. Response: {content[:100]}...")
    except Exception as e:
        raise Exception(f"API Error: {str(e)}")
