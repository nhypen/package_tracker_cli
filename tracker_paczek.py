import os

PLIK = "paczki.txt"


def wczytaj_paczki():
    paczki = []

    if os.path.exists(PLIK):
        with open(PLIK, "r", encoding="utf-8") as plik:
            for linia in plik:
                linia = linia.strip()
                if linia:
                    dane = linia.split("|")
                    if len(dane) == 4:
                        numer, nazwa, status, lokalizacja = dane
                        paczka = {
                            "numer": numer,
                            "nazwa": nazwa,
                            "status": status,
                            "lokalizacja": lokalizacja
                        }
                        paczki.append(paczka)

    return paczki


def zapisz_paczki(paczki):
    with open(PLIK, "w", encoding="utf-8") as plik:
        for paczka in paczki:
            linia = (
                f"{paczka['numer']}|"
                f"{paczka['nazwa']}|"
                f"{paczka['status']}|"
                f"{paczka['lokalizacja']}\n"
            )
            plik.write(linia)


def dodaj_paczke(paczki):
    print("\n--- Dodawanie paczki ---")
    numer = input("Podaj numer paczki: ").strip()
    nazwa = input("Podaj nazwę paczki: ").strip()
    lokalizacja = input("Podaj lokalizację paczki: ").strip()

    for paczka in paczki:
        if paczka["numer"] == numer:
            print("Paczka o takim numerze już istnieje.")
            return

    nowa_paczka = {
        "numer": numer,
        "nazwa": nazwa,
        "status": "w magazynie",
        "lokalizacja": lokalizacja
    }

    paczki.append(nowa_paczka)
    zapisz_paczki(paczki)
    print("Paczka została dodana.")


def pokaz_paczki(paczki):
    print("\n--- Lista paczek ---")

    if not paczki:
        print("Brak paczek.")
        return

    for i, paczka in enumerate(paczki, start=1):
        print(f"\nPaczka {i}")
        print(f"Numer: {paczka['numer']}")
        print(f"Nazwa: {paczka['nazwa']}")
        print(f"Status: {paczka['status']}")
        print(f"Lokalizacja: {paczka['lokalizacja']}")


def zmien_status(paczki):
    print("\n--- Zmiana statusu paczki ---")
    numer = input("Podaj numer paczki: ").strip()

    for paczka in paczki:
        if paczka["numer"] == numer:
            print("Wybierz nowy status:")
            print("1 - w magazynie")
            print("2 - w drodze")
            print("3 - dostarczona")

            wybor = input("Twój wybór: ").strip()

            if wybor == "1":
                paczka["status"] = "w magazynie"
            elif wybor == "2":
                paczka["status"] = "w drodze"
            elif wybor == "3":
                paczka["status"] = "dostarczona"
            else:
                print("Nieprawidłowy wybór.")
                return

            zapisz_paczki(paczki)
            print("Status został zmieniony.")
            return

    print("Nie znaleziono paczki o podanym numerze.")


def wyszukaj_paczke(paczki):
    print("\n--- Wyszukiwanie paczki ---")
    numer = input("Podaj numer paczki: ").strip()

    for paczka in paczki:
        if paczka["numer"] == numer:
            print("\nZnaleziono paczkę:")
            print(f"Numer: {paczka['numer']}")
            print(f"Nazwa: {paczka['nazwa']}")
            print(f"Status: {paczka['status']}")
            print(f"Lokalizacja: {paczka['lokalizacja']}")
            return

    print("Nie znaleziono paczki o podanym numerze.")


def usun_paczke(paczki):
    print("\n--- Usuwanie paczki ---")
    numer = input("Podaj numer paczki do usunięcia: ").strip()

    for paczka in paczki:
        if paczka["numer"] == numer:
            paczki.remove(paczka)
            zapisz_paczki(paczki)
            print("Paczka została usunięta.")
            return

    print("Nie znaleziono paczki o podanym numerze.")


def menu():
    paczki = wczytaj_paczki()

    while True:
        print("\n===== TRACKER PACZEK =====")
        print("1 - Dodaj paczkę")
        print("2 - Pokaż wszystkie paczki")
        print("3 - Zmień status paczki")
        print("4 - Wyszukaj paczkę")
        print("5 - Usuń paczkę")
        print("6 - Koniec")

        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            dodaj_paczke(paczki)
        elif wybor == "2":
            pokaz_paczki(paczki)
        elif wybor == "3":
            zmien_status(paczki)
        elif wybor == "4":
            wyszukaj_paczke(paczki)
        elif wybor == "5":
            usun_paczke(paczki)
        elif wybor == "6":
            print("Koniec programu.")
            break
        else:
            print("Nieprawidłowa opcja.")


menu()