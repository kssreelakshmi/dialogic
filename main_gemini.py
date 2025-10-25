import google.generativeai as genai
import os

genai_api_key = os.getenv("genai_ai_key")
genai.configure(api_key=genai_api_key)


class Dialogic:
    def __init__(self, userprompt, system_prompt):
        self.userprompt = userprompt
        self.system_prompt = system_prompt or """
You are intelligent SQL query genrator and optimising agent. 
You will be given a table schema or a sql query or general prompts for query generation. 
Your task is to generate an optimized SQL query that aligns with the user requirements.
Do not provide any explanations, only return the SQL query.
Do not enclose the SQL query in any code blocks like sql``` ```.
"""
    def main(self):
        model  = genai.GenerativeModel("gemini-2.0-flash") 
        response = model.generate_content(
            contents=f"System prompt: \n\n{self.system_prompt}\n\nUser prompt:\n\n{self.userprompt}"
            )
        return response.text


if __name__ == "__main__":
    # userprompt = """Hi  there! I have a table named 'employees' with columns 'id', 'name', 'department', and 'salary'. Can you help me write an SQL query to find the names of employees in the 'Sales' department who earn more than $50,000?"""
    # dialogic_instance = Dialogic(userprompt, system_prompt=None)
    # result = dialogic_instance.main()
    # conversation_history = []
    while True:
        user_prompt = input("You: Enter your query (or type 'exit' to quit): ")
        if user_prompt.lower() == 'exit':
            break
        dialogic_instance = Dialogic(user_prompt, system_prompt=None)
        result = dialogic_instance.main()
        print("AI:", result)