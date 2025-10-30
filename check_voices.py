import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

print("=== Available Voices ===")
for idx, voice in enumerate(voices):
    print(f"[{idx}] ID: {voice.id}")
    print(f"    Name: {voice.name}")
    print(f"    Lang: {voice.languages}")
    print(f"    Gender: {voice.gender}")
    print()
