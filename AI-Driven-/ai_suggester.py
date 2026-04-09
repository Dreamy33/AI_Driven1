import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

model = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=groq_api_key
)

code_string = """
def calculate_sum(a, b):
    result = a + b
    if result > 10:
        print("Greater than 10")
    else:
        print("Less than or equal to 10")
    return result
"""

prompt_template = PromptTemplate(
    input_variables=["code_string"],
    template="""
You are an experienced coding teacher.

Analyze the following Python code and generate suggestions for the student.

Explain:
- Code quality
- Time complexity
- Space complexity
- Naming conventions (PEP8)
- Possible improvements
- Any errors or inefficiencies

Code:
{code_string}
"""
)


def get_ai_suggestion(code_string):
    formatted_prompt = prompt_template.format(code_string=code_string)

    result = model.invoke(formatted_prompt)

    return result.content


print(get_ai_suggestion(code_string))