import os

# Mapping: Siril-Name (Ziel) : Ekos-Name (Quelle in Einzahl)
folders = {
    'lights': 'Light',
    'darks': 'Dark',
    'flats': 'Flat',
    'biases': 'Bias'
}

def setup_ekos_links():
    base_dir = os.getcwd()
    
    # SICHERHEITSCHECK: Existiert der 'Light' Ordner (Einzahl) von Ekos?
    if not os.path.isdir('Light'):
        print(f"ABBRUCH: Ordner 'Light' in {base_dir} nicht gefunden.")
        print("Stelle sicher, dass du im richtigen Verzeichnis bist.")
        return 

    print(f"Ekos-Struktur (Einzahl) erkannt in: {base_dir}")

    for siril_name, ekos_name in folders.items():
        # Falls der kleingeschriebene Ziel-Link schon existiert, überspringen
        if os.path.exists(siril_name):
            print(f"INFO: '{siril_name}' existiert bereits.")
            continue

        # Fall A: Ekos-Ordner (Einzahl, Groß) existiert -> Link erstellen
        if os.path.isdir(ekos_name):
            try:
                os.symlink(ekos_name, siril_name)
                print(f"LINK ERSTELLT: {siril_name} -> {ekos_name}")
            except OSError:
                # Fallback für Windows ohne Admin/Entwicklermodus
                os.makedirs(siril_name, exist_ok=True)
                print(f"FALLBACK: Leerer Ordner '{siril_name}' (Link fehlgeschlagen)")
        
        # Fall B: Ekos-Ordner existiert nicht -> Leeren Ordner für Siril-Skripte erstellen
        else:
            os.makedirs(siril_name, exist_ok=True)
            print(f"ORDNER ERSTELLT: '{siril_name}' (leer, da '{ekos_name}' fehlte)")

if __name__ == "__main__":
    setup_ekos_links()

