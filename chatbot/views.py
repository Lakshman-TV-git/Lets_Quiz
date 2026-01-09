from django.http import JsonResponse

def ai_chatbot(request):
    message = request.GET.get("message", "")

    if "hello" in message.lower():
        reply = "Hello! I am your quiz assistant 🤖"
    elif "rules" in message.lower():
        reply = "Each quiz has multiple choice questions. No negative marking."
    elif "score" in message.lower():
        reply = "Your score is shown after submitting the quiz."
    else:
        reply = "Ask me about quiz rules, scoring, or login."

    return JsonResponse({"reply": reply})
