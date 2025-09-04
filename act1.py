from google import genai
import config
client = genai.Client(api_key=config.GEMINI_API_KEY)
def generate_response(prompt):
    response = client.models_content(
        model="gemini-2.0-flash",
        contents=prompt)
    return response.text
def silly_prompt():
    print("welcome to the AI Prompt Engineering Tutorial")
    print("in this activity we will learn about clarity and specificity and contextual infomation in crafting prompts for AI ")
    print("\nlet's start by crafting a vague prompt, making it more specific and then adding context")
    vague_prompt = input("\nplease enter a vague prompt (e.g., 'tell me about technology'): ")
    print("\n your vague prompt : , {vague_prompt}")
    vague_response = generate_response(vague_prompt)
    print("\nAI response to vague prompt:")
    print(vague_response)
    specific_prompt = input("\nnow, please enter a more specific version of your prompt (e.g., 'explain how AI works in self driving cars'): ")
    print("\n your specific prompt : , {specific_prompt}")
    specific_response = generate_response(specific_prompt)
    print("\nAI response to specific prompt:")
    print(specific_response)
    context_prompt = input("\nfinally, please add some context to your specific prompt (e.g., 'given the advancements in autonomous vehicles,explain how AI works in self driving cars to make real time driving decisions'): ")
    print("\n your context prompt : , {context_prompt}")
    contextual_response = generate_response(context_prompt)
    print("\nAI response to contextual prompt:")
    print(contextual_response)
    print("\n reflection:")
    print("1. How did the AI's responses change as you made your prompts more specific and added context?")
    print("2. how did the AI's response improve with the added context?")
    print("3. Which prompt produced the most relevant and tailored response? why?")
silly_prompt()