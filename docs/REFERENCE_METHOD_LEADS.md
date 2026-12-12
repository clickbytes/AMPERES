# Otwarte zbiory do sprawdzenia metod walidacji

## LG M50T · dwa prądy rozładowania i relaksacja

Rozpoznanie metadanych 2026-12-12 UTC. [Kirkaldy i in., Zenodo 7235858, v1](https://zenodo.org/records/7235858) identyfikuje ogniwa LG GBM50T2170 oraz cykler Biologic BCS-815. W długim teście referencyjnym autorzy opisują rozładowania C/10 i C/2 między 4,2 V i 2,5 V oraz impulsy GITT przy 0,5C z godzinnym odpoczynkiem. Długi i krótki test referencyjny wykonano przy deklarowanych 25°C. Opis chłodzenia od podstawy wymaga rozróżnienia temperatury stanowiska, otoczenia i powierzchni ogniwa. [Publikacja autorów](https://doi.org/10.1021/acsaem.2c02047)

Ten układ obserwacji nadaje się do przygotowania osobnego testu modelu skupionego. Można przewidzieć napięcie przy drugim prądzie po dopasowaniu do pierwszego, a przebieg po impulsie wykorzystać do sprawdzenia, czy model odróżnia spadek natychmiastowy od wolniejszej relaksacji. Zestaw dopasowania i walidacji trzeba rozdzielić przed odczytem wyników. Należy sprawdzić dostępność surowych znaczników czasu, napięcia, prądu, oznaczeń prób i warunków termicznych dla tego samego ogniwa oraz odłożyć całe dodatkowe ogniwo do oceny przenoszenia modelu.

Format 21700 i program stałoprądowy wyłączają ten zbiór z dopasowanego porównania R03.

### Pliki i przypadek kontrolny

Sekcja szeregów czasowych w [rekordzie Zenodo](https://zenodo.org/records/7235858) opisuje eksport z cyklera do CSV, podzielony według kroków testu. Wymienia czas, napięcie, prąd, ładunek i temperaturę. Rekord podaje licencję CC BY 4.0 i jeden ZIP o rozmiarze 850,4 MB, `Battery Degradation Data.zip`, o deklarowanym MD5 `1f8f32edc26bdb8ed79163ace038170e`. Odczyt dotyczył metadanych. Sumy nie przeliczono, plików nie otwarto, jednostki i ciągłość między krokami pozostają do sprawdzenia.

Autorzy zachowali wadliwy zapis dla ogniwa A w eksperymencie 5 podczas RPT4 i wskazali błędne połączenie elektryczne. Oznaczyć ten przypadek przed podziałem danych. Powinien pozostać dostępny oddzielnie do sprawdzenia, czy walidator wykrywa problem, przy zachowaniu niezależnego pomiaru jako podstawy oceny modelu. Przed wczytaniem wybranego eksportu trzeba ustalić przypisanie plików do testów i zamrozić wybór poprawnego ogniwa, podział przebiegów, kryterium braków i miarę błędu. Nie wykonano dopasowania.

[Odczyt katalogu ZIP](../experiments/R03/I-0030/RESULT.md) potwierdził obecność ścieżek do RPT0 i RPT4 dla tego samego ogniwa. Do następnego protokołu potrzebne są jeszcze ścieżki drugiego prądu i impulsów dla zdrowego ogniwa z kompletem prób oraz zakresy bajtów tych wpisów. RPT4 z błędem nie powinien wchodzić do dopasowania ani do oceny błędu predykcji dla poprawnych danych.
