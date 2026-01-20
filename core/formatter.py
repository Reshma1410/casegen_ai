def format_test_cases_as_table(test_cases: list) -> list:
    """
    Formatting utility if needed. 
    Currently, the generator returns a list of dicts which is already suitable for Streamlit.
    This function verifies structure and adds any missing keys with default values.
    """
    required_keys = [
        "Test ID", "Scenario", "Steps", "Expected Result", 
        "Test Type", "Risk", "Priority", "Automation Suitable"
    ]
    
    formatted = []
    for tc in test_cases:
        # Ensure all keys exist
        item = {key: tc.get(key, "N/A") for key in required_keys}
        formatted.append(item)
        
    return formatted
