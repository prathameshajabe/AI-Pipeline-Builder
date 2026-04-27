import anthropic

def generate_pipeline(user_description):
    client = anthropic.Anthropic(api_key="YOUR_API_KEY_HERE")
    
    prompt = f"""
    You are a data engineering expert.
    User wants to build this data pipeline: {user_description}
    
    Generate clean Python code using Pandas and SQL.
    Include comments explaining each step.
    Return ONLY the code, nothing else.
    """
    
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return message.content[0].text