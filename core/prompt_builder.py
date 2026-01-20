import json

def build_prompt(user_story: str) -> list:
    """
    Constructs the chat messages for the OpenAI API to generate test cases.
    """
    system_prompt = """You are a senior QA Test Engineer. Your task is to generate comprehensive, high-quality test cases based on the provided User Story or Feature Description.

Output format must be a raw JSON list of objects (no markdown formatting, no code blocks).
Each object should have these keys:
- "Test ID": string (e.g., TC001)
- "Scenario": string
- "Steps": string (numbered list)
- "Expected Result": string
- "Test Type": string (Positive, Negative, or Edge)
- "Risk": string (High, Medium, Low)
- "Priority": string (P0, P1, P2)
- "Automation Suitable": string (Yes, No)

Include:
1. Happy path scenarios.
2. Common negative scenarios (invalid inputs, timeouts, etc.).
3. Edge cases relative to the feature.
4. Security or performance checks if relevant.
"""

    user_prompt = f"""User Story / Feature Description:
{user_story}

Generate the test cases now in the specified JSON format.
"""

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
