cat > chatbot.py << 'EOF'
import google.auth
import vertexai
from vertexai.generative_models import GenerativeModel

credentials, project_id = google.auth.default()

PROJECT_ID = "teste-gemini-504621"
REGION = "us-central1"

vertexai.init(project=PROJECT_ID, location=REGION, credentials=credentials)

model = GenerativeModel("gemini-2.5-flash")
chat = model.start_chat()

print("Chatbot started! Type 'exit' to quit.\n")

while True:
    answer = input("You: ")
    if answer.lower() == "exit":
        print("see you later")
        break
    answer = chat.send_message(answer)
    print(f"Gemini: {answer.text}\n")
EOF