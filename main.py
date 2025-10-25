from openai import OpenAI
import os

openai_api_key = os.getenv('openai_api_key')

class Dialogic:
    def __init__(self, userprompt, system_prompt):
        self.userprompt = userprompt
        self.system_prompt = system_prompt or """
You are intelligent SQL query genrator and optimising agent. 
You will be given a table schema or a sql query or general prompts for query generation. 
Your task is to generate an optimized SQL query that aligns with the user requirements.
"""
    def main(self):
        client = OpenAI(api_key=openai_api_key)
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": self.userprompt}
            ]
        )
        return response.choices[0].message.content


if __name__ == "__main__":
    userprompt = """Hi  there! I have a table named 'employees' with columns 'id', 'name', 'department', and 'salary'. Can you help me write an SQL query to find the names of employees in the 'Sales' department who earn more than $50,000?"""
    dialogic_instance = Dialogic(userprompt, system_prompt=None)
    result = dialogic_instance.main()
    breakpoint()
