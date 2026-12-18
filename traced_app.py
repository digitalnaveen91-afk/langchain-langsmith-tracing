from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "Explain Artificial Intelligence in simple words.",
    "Give me three benefits of digital marketing.",
    "Write a short motivational quote about learning AI.",
]

for prompt in prompts:
    print("\nPrompt:", prompt)
    print("Answer:", llm.invoke(prompt).content)
