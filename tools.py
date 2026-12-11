import subprocess
import webbrowser
from ddgs.ddgs import DDGS


def open_website(url: str) -> str:
    """Öffnet eine Webseite im Standardbrowser."""
    webbrowser.open(url)
    return f"Die Seite {url} wurde erfolgreich geöffnet."


def open_program(app_name: str) -> str:
    """Startet ein bekanntes Programm auf dem Ubuntu-System."""
    programme = {
        "vscode": ["code"],
        "vs code": ["code"],
        "terminal": ["x-terminal-emulator"],
        "browser": ["firefox"],
        "firefox": ["firefox"],
        "dateien": ["nautilus"],
        }

    befehl = programme.get(app_name.lower().strip())

    if not befehl:
        return f"Das Programm '{app_name}' kenne ich noch nicht."

    try:
        subprocess.Popen(befehl, start_new_session=True)
        return f"Das Programm '{app_name}' wurde gestartet."
    except Exception as e:
        return f"Fehler beim Starten: {e}"
    
def web_search(query: str) -> str:
    """Sucht im Internet nach aktuellen Informationen und Nachrichten."""
    try:
        # Erst Nachrichten suchen, falls leer dann normale Websuche
        ergebnisse = list(DDGS().news(query, region="de-de", max_results=3))
        if not ergebnisse:
            ergebnisse = list(DDGS().text(query, region="de-de", max_results=3))

        if not ergebnisse:
            return "FEHLER: DuckDuckGo hat 0 Treffer zurückgegeben."

        treffer = []
        for eintrag in ergebnisse:
            titel = eintrag.get("title", "")
            info = eintrag.get("body", "")
            treffer.append(f"Titel: {titel}\nInfo: {info}")

        fertiger_text = "\n\n".join(treffer)
        print(f"[Web-Ergebnis an KI übergeben: {len(treffer)} Treffer]")
        return fertiger_text
    except Exception as e:
        print(f"[Web-Fehler: {e}]")
        return f"Fehler bei der Websuche: {e}"