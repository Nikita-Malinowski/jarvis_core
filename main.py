print("Jarvis core online!")

import ollama
from datetime import datetime 
from tools import open_website, open_program, web_search

heute = datetime.now().strftime("%d.%m.%Y")

verlauf = [
    {
        "role": "system",
        "content": (
            f"Du bist JARVIS auf einem Ubuntu-Laptop. Heute ist der {heute}. "
            "Antworte immer auf Deutsch. Nutze open_website für Webseiten, "
            "open_program für Programme und web_search für aktuelle Infos. "
            "Fasse die Ergebnisse von web_search danach klar für den Nutzer zusammen."
        ),
    }
]

# Verknüpfung zwischen dem Funktionsnamen und der echten Python-Funktion
werkzeuge = {
    "open_website": open_website,
    "open_program": open_program,
    "web_search": web_search 
}

print("JARVIS mit Browser-Zugriff bereit! (Tippe 'exit' zum Beenden)\n")

while True:
    frage = input("Du: ")
    if frage.lower() == "exit":
        break

    verlauf.append({"role": "user", "content": frage})

    # Wir geben Ollama jetzt unsere Funktion als Werkzeug mit!
    antwort = ollama.chat(model="llama3.2", messages=verlauf, tools=[open_website, open_program, web_search])
    nachricht = antwort["message"]

    # Prüfen: Will die KI ein Werkzeug benutzen?
    if nachricht.get("tool_calls"):
        verlauf.append(nachricht)  # Werkzeug-Wunsch ins Protokoll schreiben

        for auftrag in nachricht["tool_calls"]:
            name = auftrag["function"]["name"]          # z. B. "open_website"
            daten = auftrag["function"]["arguments"]    # z. B. {"url": "https://www.youtube.com"}
            print(f"[System -> Starte {name} mit {daten}]")

            # Echte Funktion aus tools.py ausführen
            ergebnis = werkzeuge[name](**daten)
            # Ergebnis der Aktion zurück ins Protokoll schreiben
            verlauf.append({"role": "tool", "name": name, "content": ergebnis})

        # Finale Antwort von JARVIS abholen, nachdem der Browser geöffnet wurde
        finale_antwort = ollama.chat(model="llama3.2", messages=verlauf)
        text = finale_antwort["message"]["content"]
    else:
        # Normale Antwort, falls kein Werkzeug nötig war
        text = nachricht["content"]

    print(f"\nJARVIS: {text}\n")
    verlauf.append({"role": "assistant", "content": text})