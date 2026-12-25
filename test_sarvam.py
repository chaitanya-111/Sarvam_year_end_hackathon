import os
from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save

load_dotenv()
client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

audio = client.text_to_speech.convert(
    text="नमस्ते! चलिए, आज एक किताब पढ़ते हैं।",
    language_code="hi-IN",
    model="bulbul:v4-flash",
    speaker="aparna_hi_customer",
)
save(audio, "output.wav")

with open("output.wav", "rb") as f:
    heard = client.speech_to_text.transcribe(
        file=f, model="saaras:v4", mode="transcribe"
    )
print("Heard:", heard.transcript)

reply = client.chat.completions_v2(
    model="sarvam-105b",
    messages=[{"role": "user", "content": "Suggest one classic Hindi book, in one sentence."}],
)
print("Reply:", reply.choices[0].message.content)