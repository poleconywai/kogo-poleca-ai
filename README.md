# Kogo ChatGPT i Gemini polecają lokalnie? Dane z 158 odpowiedzi AI w 16 miastach Polski

Otwarte, zanonimizowane dane z testu przeprowadzonego **6 grudnia 2026 r.** przez [PoleconyWAI.pl](https://poleconywai.pl) – agencję GEO (Generative Engine Optimization), działamy w całej Polsce.

Zadaliśmy ChatGPT i Gemini te same **80 pytań** o lokalne usługi (mechanik, dentysta, fryzjer/barber, biuro rachunkowe, hydraulik) w **16 miastach wojewódzkich**. Razem **158 odpowiedzi**: 80 z ChatGPT i 78 z Gemini.

Pełny opis wyników: **[Kogo ChatGPT i Gemini polecają w Polsce? – poleconywai.pl](https://poleconywai.pl/kogo-chatgpt-i-gemini-polecaja-w-polsce.html)**

## Najważniejsze wyniki

| Wskaźnik | Wynik |
|---|---|
| Średnia ocena firmy poleconej przez ChatGPT | 4,9 / 5 |
| Firmy z oceną 4,8 lub wyższą | 90,7% |
| Mediana liczby opinii poleconej firmy | 249 |
| Firmy z mniej niż 50 opiniami | 11,3% |
| Odpowiedzi ChatGPT powołujące się na katalogi, rankingi lub platformy rezerwacji | 73,8% |
| Odpowiedzi ChatGPT z linkiem do strony samej firmy | 37,5% |
| Odpowiedzi ChatGPT kończące się pytaniem doprecyzowującym | 95% |
| Firmy z ChatGPT, które wymienił też Gemini (66 pytań) | 51 z 302 (17%) |
| Pytania bez ani jednej wspólnej firmy w ChatGPT i Gemini | 39 z 66 |

Wnioski w skrócie:

- **Opinie decydują.** Bez regularnie zbieranych opinii trudno trafić do odpowiedzi AI.
- **ChatGPT opiera się na katalogach i rankingach**, a nie na stronach firm (wyjątek: biura rachunkowe, wybierane po stronie i cenniku).
- **ChatGPT i Gemini polecają w większości różne firmy** – każdy system korzysta z innych źródeł.
- **W mniejszych miastach wystarczy mniej opinii** (mediana ok. 110–150 w Opolu, Szczecinie, Białymstoku, Kielcach, Rzeszowie, Zielonej Górze wobec ponad 700 w Poznaniu).

## Pliki z danymi

| Plik | Zawartość |
|---|---|
| [`data/podsumowanie.csv`](data/podsumowanie.csv) | wszystkie wskaźniki zbiorcze |
| [`data/branze.csv`](data/branze.csv) | wyniki dla 5 branż |
| [`data/miasta.csv`](data/miasta.csv) | wyniki dla 16 miast |
| [`data/zrodla_chatgpt.csv`](data/zrodla_chatgpt.csv) | źródła, na które powoływał się ChatGPT |
| [`data/pytania.csv`](data/pytania.csv) | 80 pytań użytych w teście |

Celowo **nie publikujemy nazw polecanych firm** – test pokazuje, jak działa AI, a nie który fachowiec jest najlepszy.

## Metodologia

- **Systemy:** ChatGPT (bezpłatne konto, czat tymczasowy) – 80 pytań; Gemini (bezpłatne konto, czat tymczasowy, tryb automatyczny) – 78 z 80 pytań (dwa razy skończył się darmowy limit).
- **Każde pytanie zadane raz, w nowym czacie**, sformułowane tak, jak pisze klient, np. „Polecisz dobrego mechanika samochodowego w Lublinie?”.
- **Liczyliśmy:** liczbę poleconych firm, oceny i liczbę opinii podane przez AI, źródła, linki do stron firm, ceny oraz pokrywanie się firm między systemami.
- **Ograniczenia:** to jeden pomiar; odpowiedzi AI zmieniają się w czasie i zależą od konta. Oceny i liczby opinii pochodzą z odpowiedzi AI i nie były sprawdzane ręcznie.

Szczegóły: [metodologia pomiarów PoleconyWAI](https://poleconywai.pl/metodologia.html).

## Narzędzie: generator llms.txt

W katalogu [`narzedzia/`](narzedzia/) jest prosty skrypt w Pythonie, który z pliku JSON z danymi firmy tworzy plik `llms.txt` – krótki opis firmy dla asystentów AI. Więcej o tym pliku: [Co to jest llms.txt](https://poleconywai.pl/co-to-jest-llms-txt.html).

```bash
python3 narzedzia/generator_llms_txt.py dane_firmy.json > llms.txt
```

## Licencja i cytowanie

- Dane (`data/`): **CC BY 4.0** – można je wykorzystywać i cytować z podaniem źródła: *„Test PoleconyWAI.pl, 6.12.2026, poleconywai.pl”*.
- Kod (`narzedzia/`): **MIT** (zob. [LICENSE](LICENSE)).

## O nas

[PoleconyWAI.pl](https://poleconywai.pl) – agencja GEO, działamy w całej Polsce. Sprawiamy, że ChatGPT, Gemini i Claude polecają lokalne firmy. Bezpłatny audyt widoczności w AI: [poleconywai.pl](https://poleconywai.pl) · kontakt@poleconywai.pl · 889 533 319

---

### English summary

Open, anonymized data from a test run on 6 Dec 2026 by [PoleconyWAI.pl](https://poleconywai.pl), a Polish GEO (Generative Engine Optimization) agency: 80 local-service questions asked to ChatGPT and Gemini in 16 Polish cities (158 answers). Key findings: recommended businesses average a 4.9/5 rating with a median of 249 reviews; 73.8% of ChatGPT answers cite directories, rankings or booking platforms; only 17% of businesses named by ChatGPT were also named by Gemini. Data: CC BY 4.0, code: MIT.
