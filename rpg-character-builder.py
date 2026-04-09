def create_character(name, strength, intelligence, charisma):

    # --- NAME VALIDIERUNG ---

    # Ist der Name überhaupt ein String (Text)?
    if not isinstance(name, str):
        return "The character name should be a string"

    # Ist der Name leer?
    if name == "":
        return "The character should have a name"

    # Ist der Name länger als 10 Zeichen?
    if len(name) > 10:
        return "The character name is too long"

    # Enthält der Name ein Leerzeichen?
    if " " in name:
        return "The character name should not contain spaces"


    # --- STATS VALIDIERUNG ---

    # Sind alle drei Stats ganze Zahlen (integers)?
    if not all(isinstance(s, int) and not isinstance(s, bool)
               for s in [strength, intelligence, charisma]):
        return "All stats should be integers"

    # Ist einer der Werte kleiner als 1?
    if any(s < 1 for s in [strength, intelligence, charisma]):
        return "All stats should be no less than 1"

    # Ist einer der Werte größer als 4?
    if any(s > 4 for s in [strength, intelligence, charisma]):
        return "All stats should be no more than 4"

    # Ergeben alle Stats zusammen 7?
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"


    # --- CHARAKTER AUSGABE ---

    # Hilfsfunktion: baut die Punkte-Leiste
    def build_bar(stat):
        return "●" * stat + "○" * (10 - stat)

    # Alles zusammenbauen
    result = (
        f"{name}\n"
        f"STR {build_bar(strength)}\n"
        f"INT {build_bar(intelligence)}\n"
        f"CHA {build_bar(charisma)}"
    )

    return result


if __name__ == "__main__":
    print(create_character("ren", 4, 2, 1))