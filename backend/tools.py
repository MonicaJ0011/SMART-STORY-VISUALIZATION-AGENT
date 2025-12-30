import requests
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import tool
import config

# Wikipedia Tool for story/book research
wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())

@tool
def search_story_summary(query: str) -> str:
    """Searches for a summary of a book or story using Wikipedia."""
    return wikipedia.run(query)

@tool
def generate_scene_image(prompt: str) -> str:
    """
    Generates an image for a specific story scene using DALL-E 3 via OpenRouter.
    Returns the URL of the generated image.
    """
    headers = {
        "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # We use the OpenRouter API for image generation
    # Some models on OpenRouter support images. We'll try to use a standard OpenAI DALL-E 3 endpoint if available
    # or a generic OpenRouter image generation flow.
    # Note: OpenRouter handles OpenAI models by routing them.
    
    payload = {
        "model": config.IMAGE_MODEL,
        "prompt": prompt,
        "n": 1,
        "size": "1024x1024"
    }
    
    try:
        response = requests.post(f"{config.OPENROUTER_BASE_URL}/images/generations", headers=headers, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            return data['data'][0]['url']
        elif response.status_code == 402:
            return "Error (402): Insufficient credits on your OpenRouter account to generate this image. Please add credits to see the visualization."
        else:
            return f"Error ({response.status_code}): {response.text}"
    except Exception as e:
        return f"Request failed: {str(e)}"

@tool
def extract_scenes_and_characters(story_text: str) -> str:
    """
    This tool is a placeholder for the reasoning logic. 
    In a real agent, the LLM will do this directly, but providing it as a tool
    allows the agent to structure its output.
    """
    # This might actually be better handled by the LLM in the agent's scratchpad
    # but we can provide a structured tool if needed.
    pass
