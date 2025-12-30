import google.generativeai as genai
import config
from tools import search_story_summary, generate_scene_image
import json

class SmartStoryAgent:
    def __init__(self):
        # Configure Gemini with the new API key
        genai.configure(api_key=config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.chat = self.model.start_chat(history=[])
        
        self.system_instruction = """You are an autonomous Smart Story Visualization Agent.
Your goal is to take a book or story name, fetch its summary, extract key scenes and characters, and generate an image for each scene.

Follow these steps:
1. Search for the story summary using the search_story_summary tool.
2. Analyze the summary to identify the most visually interesting scenes and key characters.
3. For each scene, create a detailed prompt for an image generator (animated, cinematic style).
4. Use the generate_scene_image tool to create an image for each scene.
5. Provide a final report.

Available Tools:
- search_story_summary(query): Searches for a book summary.
- generate_scene_image(prompt): Generates an image from a prompt.

Respond in JSON format with 'thought', 'tool', 'tool_input', or 'final_report'.
Everything you output MUST be valid JSON."""

    def run(self, user_input):
        current_input = f"{self.system_instruction}\n\nUser Input: {user_input}"
        
        max_iterations = 12
        for i in range(max_iterations):
            print(f"\n[Agent Step {i+1}]")
            try:
                # Use Gemini to generate the next step
                response = self.chat.send_message(current_input)
                content = response.text
                
                # Cleanup content if it has markdown code blocks
                if "```json" in content:
                    content = content.split("```json")[1].split("```")[0]
                elif "```" in content:
                    content = content.split("```")[1].split("```")[0]
                
                data = json.loads(content.strip())
                
                if "final_report" in data:
                    return data["final_report"]
                
                if "tool" in data and "tool_input" in data:
                    tool_name = data["tool"]
                    tool_input = data["tool_input"]
                    
                    print(f"Thought: {data.get('thought')}")
                    print(f"Using tool: {tool_name}")
                    
                    result = ""
                    if tool_name == "search_story_summary":
                        result = search_story_summary.run(tool_input)
                    elif tool_name == "generate_scene_image":
                        result = generate_scene_image.run(tool_input)
                    else:
                        result = f"Error: Tool {tool_name} not found."
                    
                    print(f"Tool result: {result[:100]}...")
                    current_input = f"Tool Result: {result}"
                else:
                    print(f"No tool call found in JSON: {data}")
                    current_input = "Please provide the next step in JSON format with 'thought' and 'tool' or 'final_report'."
            except Exception as e:
                print(f"Error in agent iteration: {e}")
                # Sometimes Gemini might not output JSON, so we remind it
                current_input = "Error occurred. Please provide your response in valid JSON format with 'thought' and either 'tool'/'tool_input' or 'final_report'."
        
        return "Max iterations reached."

def create_story_agent():
    return SmartStoryAgent()
