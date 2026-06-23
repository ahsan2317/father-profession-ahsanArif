print("================================")
print(" Father Profession ChatBot ")
print("================================")

while True:

    user = input("\nYou: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Ask me about my father's profession.")

    elif "profession" in user:
        print("Bot: My father is a Mechanical Engineer.")

    elif "current post" in user:
        print("Bot: My father is currently working as a Chief Engineer.")

    elif "experience" in user:
        print("Bot: My father has 18 years of experience in Mechanical Engineering.")

    elif "promotion" in user:
        print("Bot: He can be promoted to Engineering Director, Technical Director, or General Manager depending on the organization.")

    elif "responsibilities" in user:
        print("Bot: He supervises engineering projects, manages technical teams, and ensures quality standards.")

    elif "skills" in user:
        print("Bot: Leadership, project management, problem solving, and mechanical design skills are required.")

    elif "bye" in user or "exit" in user:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand. Please ask another question.")