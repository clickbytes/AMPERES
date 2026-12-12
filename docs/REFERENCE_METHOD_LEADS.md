# Otwarte zbiory do sprawdzenia metod walidacji

## LG M50T · dwa prądy rozładowania i relaksacja

Rozpoznanie metadanych 2026-12-12 UTC. [Kirkaldy i in., Zenodo 7235858, v1](https://zenodo.org/records/7235858) identyfikuje ogniwa LG GBM50T2170 oraz cykler Biologic BCS-815. W długim teście referencyjnym autorzy opisują rozładowania C/10 i C/2 między 4,2 V i 2,5 V oraz impulsy GITT przy 0,5C z godzinnym odpoczynkiem. Długi i krótki test referencyjny wykonano przy deklarowanych 25°C. Opis chłodzenia od podstawy wymaga rozróżnienia temperatury stanowiska, otoczenia i powierzchni ogniwa. [Publikacja autorów](https://doi.org/10.1021/acsaem.2c02047)

Ten układ obserwacji nadaje się do przygotowania osobnego testu modelu skupionego. Można przewidzieć napięcie przy drugim prądzie po dopasowaniu do pierwszego, a przebieg po impulsie wykorzystać do sprawdzenia, czy model odróżnia spadek natychmiastowy od wolniejszej relaksacji. Zestaw dopasowania i walidacji trzeba rozdzielić przed odczytem wyników. Należy sprawdzić dostępność surowych znaczników czasu, napięcia, prądu, oznaczeń prób i warunków termicznych dla tego samego ogniwa oraz odłożyć całe dodatkowe ogniwo do oceny przenoszenia modelu.

Format 21700 i program stałoprądowy wyłączają ten zbiór z dopasowanego porównania R03.

### Pliki i przypadek kontrolny

Sekcja szeregów czasowych w [rekordzie Zenodo](https://zenodo.org/records/7235858) opisuje eksport z cyklera do CSV, podzielony według kroków testu. Wymienia czas, napięcie, prąd, ładunek i temperaturę. Rekord podaje licencję CC BY 4.0 i jeden ZIP o rozmiarze 850,4 MB, `Battery Degradation Data.zip`, o deklarowanym MD5 `1f8f32edc26bdb8ed79163ace038170e`. Odczyt dotyczył metadanych. Sumy nie przeliczono, plików nie otwarto, jednostki i ciągłość między krokami pozostają do sprawdzenia.

Autorzy zachowali wadliwy zapis dla ogniwa A w eksperymencie 5 podczas RPT4 i wskazali błędne połączenie elektryczne. Oznaczyć ten przypadek przed podziałem danych. Powinien pozostać dostępny oddzielnie do sprawdzenia, czy walidator wykrywa problem, przy zachowaniu niezależnego pomiaru jako podstawy oceny modelu. Przed wczytaniem wybranego eksportu trzeba ustalić przypisanie plików do testów i zamrozić wybór poprawnego ogniwa, podział przebiegów, kryterium braków i miarę błędu. Nie wykonano dopasowania.

[Odczyt katalogu ZIP](../experiments/R03/I-0030/RESULT.md) potwierdził obecność ścieżek do RPT0 i RPT4 dla tego samego ogniwa. Do następnego protokołu potrzebne są jeszcze ścieżki drugiego prądu i impulsów dla zdrowego ogniwa z kompletem prób oraz zakresy bajtów tych wpisów. RPT4 z błędem nie powinien wchodzić do dopasowania ani do oceny błędu predykcji dla poprawnych danych.

### Wynik wstępny i następny sprawdzian

Katalog zawiera komplet nazw dla 17 ogniw. Dla ogniwa D z eksperymentu 1 zweryfikowano już dwa przebiegi stałoprądowe. Stała korekta wyznaczona z początku przebiegu C/2 obniżyła średni błąd bezwzględny na późniejszym odcinku z 105,8 do 19,8 mV. Po korekcie prognoza zawyżała napięcie w całym ocenianym zakresie. [Dopasowanie nazw](../experiments/R03/I-0031/RESULT.md) · [Kontrola CSV](../experiments/R03/I-0032/RESULT.md) · [Porównanie prognoz](../experiments/R03/I-0033/RESULT.md)

Do sprawdzenia przenoszenia użyć ogniwa E lub F z tej samej grupy temperatury i wybrać je przed odczytem napięć. Porównać indywidualną krzywą C/10 tego ogniwa bez korekty ze stałą korektą wyznaczoną wcześniej na D. Dopiero po tych obliczeniach osobno ocenić korektę dopasowaną do wczesnego fragmentu C/2 drugiego ogniwa. Pierwsze porównanie sprawdza przenoszenie poprawki między ogniwami. Drugie sprawdza powtarzalność procedury przy nowym dopasowaniu. Zanotować wspólny zakres oddanego ładunku, temperaturę i ograniczenie wynikające ze wspólnego stanowiska pomiarowego. Zamrozić wybrany przypadek oraz kryteria przed odczytem.

Wykonano ten test dla E. Przeniesiona korekta dała 22,2 mV średniego błędu bezwzględnego, przy 108,2 mV bez korekty i 20,9 mV po ponownym dopasowaniu. Krzywa C/10 pochodziła z E we wszystkich wariantach. Następny test może rozróżnić chwilowy spadek napięcia od wolniejszej relaksacji na impulsach GITT. Na podstawie porównania dwóch stałych prądów nie da się ustalić ich względnego wkładu. [Wynik przeniesienia korekty](../experiments/R03/I-0034/RESULT.md)

### Odpoczynek po impulsie

W danych ogniwa D mediana wzrostu napięcia między wczesnym i późnym oknem wyniosła 44,8 mV przy jednoczesnym spadku rejestrowanej temperatury. Pierwsze uruchomienie porównania modeli zatrzymała kontrola skrótu pliku po wyborze niewłaściwego wpisu ZIP. Po poprawieniu odczytu czasowy model wykładniczy obniżył średni błąd na 13 późniejszych przerwach z 50,6 do 22,4 mV. Model warunkowy, korzystający z temperatury mierzonej w trakcie odpoczynku, uzyskał 20,4 mV. Każdy z modeli nadal średnio zaniża przyrost napięcia. [Pomiar po impulsie](../experiments/R03/I-0035/RESULT.md) · [Zachowany błąd](../experiments/R03/I-0036/RESULT.md) · [Porównanie modeli](../experiments/R03/I-0037/RESULT.md)

Wyniki uzasadniają dalsze porównanie modelu skupionego ze stanem relaksacji i modelu z osobnym stanem termicznym. Odtworzenie kształtu krzywej w jednym przypadku nie wyznacza mechanizmu ani potrzeby modelu 3D. Następna ocena powinna użyć wcześniej nieodczytanego eksportu oraz sprawdzić, czy poprawa pozostaje przy porównywalnych oknach i warunkach termicznych. Model wykorzystujący temperaturę zmierzoną w trakcie testu i prognoza bez tego sygnału mają różne wymagania wejściowe. [Protokół porównania](../experiments/R03/I-0036/PROTOCOL.md)

Na wcześniej nieodczytanym przebiegu GITT ogniwa E zamrożony model wykładniczy z D zmniejszył średni błąd z 40,7 do 14,8 mV i poprawił przewidywanie względem modelu stałego dla wszystkich 25 przerw. Model korzystający z rejestrowanej temperatury uzyskał 22,0 mV. E dostarczało napięcie kotwiczące z 10. sekundy każdej przerwy. W następnym sprawdzianie predykcji pod obciążeniem trzeba wyznaczyć stan początkowy z informacji dostępnych przed rozpoczęciem profilu, a parametry rozdzielić za pomocą danych z różnych temperatur lub czasów impulsu. Wartość 80 s z D pozostaje parametrem konkretnego dopasowania. [Test na ogniwie E](../experiments/R03/I-0038/RESULT.md)
