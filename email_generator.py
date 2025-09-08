from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
# 2. Create a prompt template for email generation
email_template = """
Write a professional email based on the following key points:

{key_points}

Tone: {tone}
"""
# 3. Create the PromptTemplate object
prompt = PromptTemplate(
    input_variables=["key_points", "tone"],
    template=email_template
)
# 4. Fill the prompt with sample key points and tone
final_prompt = prompt.format(
    key_points="1. Meeting rescheduled to Monday\n2. Discuss project deadlines\n3. Confirm team availability",
    tone="formal"
)

print(final_prompt)
# 5. Load the Ollama model
llm = ChatOllama(model="llama3.2")

# Send the filled prompt to the model
response = llm.invoke(final_prompt)

# Print the generated email
print("Generated Email:\n", response.content)
