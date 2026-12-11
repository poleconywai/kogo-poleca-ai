#!/usr/bin/env python3
"""Prosty generator pliku llms.txt dla strony lokalnej firmy.

llms.txt to plik w katalogu głównym strony (https://twojafirma.pl/llms.txt),
który w kilku linijkach mówi asystentom AI, czym zajmuje się firma
i które podstrony są najważniejsze.

Użycie:
    python3 generator_llms_txt.py dane_firmy.json > llms.txt

Przykładowy dane_firmy.json:
{
  "nazwa": "Auto Serwis Kowalski",
  "opis": "Warsztat samochodowy w Krośnie: mechanika, diagnostyka komputerowa, klimatyzacja.",
  "adres": "ul. Przykładowa 1, 38-400 Krosno",
  "telefon": "123 456 789",
  "godziny": "pon.–pt. 8:00–17:00, sob. 8:00–13:00",
  "obszar": "Krosno i okolice",
  "strony": [
    {"tytul": "Cennik", "url": "https://example.pl/cennik", "opis": "ceny usług"},
    {"tytul": "Kontakt", "url": "https://example.pl/kontakt", "opis": "adres, mapa, telefon"}
  ],
  "faq": [
    {"pytanie": "Czy naprawiacie auta elektryczne?", "odpowiedz": "Tak, mamy uprawnienia SEP do pojazdów hybrydowych i elektrycznych."}
  ]
}

Licencja: MIT. Autor: PoleconyWAI.pl (https://poleconywai.pl).
"""
import json
import sys


def zbuduj(d: dict) -> str:
    linie = [f"# {d['nazwa']}", "", f"> {d['opis']}", ""]
    dane = [("Adres", d.get("adres")), ("Telefon", d.get("telefon")),
            ("Godziny otwarcia", d.get("godziny")), ("Obszar działania", d.get("obszar"))]
    for etykieta, wartosc in dane:
        if wartosc:
            linie.append(f"- {etykieta}: {wartosc}")
    if d.get("strony"):
        linie += ["", "## Najważniejsze strony", ""]
        for s in d["strony"]:
            opis = f": {s['opis']}" if s.get("opis") else ""
            linie.append(f"- [{s['tytul']}]({s['url']}){opis}")
    if d.get("faq"):
        linie += ["", "## Częste pytania", ""]
        for f in d["faq"]:
            linie.append(f"- {f['pytanie']} {f['odpowiedz']}")
    return "\n".join(linie) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Użycie: python3 generator_llms_txt.py dane_firmy.json > llms.txt")
    with open(sys.argv[1], encoding="utf-8") as plik:
        print(zbuduj(json.load(plik)), end="")
