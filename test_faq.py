from faq_matcher import find_best_faq

while True:

    question = input("\nAsk your question: ")

    if question.lower() == "exit":
        break

    answer = find_best_faq(question)

    print("\nChatbot:", answer)
    