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

## Nebl i in. · Przebiegi przy stałej mocy

Rozpoznanie 2026-12-12 UTC. [Pierwotny rekord danych Nebl i in.](https://data.mendeley.com/datasets/ptxpzt876r/1), wersja 1 z 2020-05-28, DOI 10.17632/ptxpzt876r.1, opisuje pomiary rozładowania przy stałej mocy i podaje CC BY NC 3.0. Odczytano opis rekordu. Lista plików nie pojawiła się w odczytanym widoku. [Przegląd literatury, cytowania 120–121](https://www.research.ed.ac.uk/files/206117798/Batteries_Li_ion_battery_data_and_where_to_find_it_final_draft_.pdf) wskazuje cylindryczne ogniwa 18650 i nominalne otoczenie 25°C. To informacja wtórna. Nie potwierdzono żadnego modelu REF ani przebiegu przy 2,16 W.

W następnym odczycie ustalić najpierw, czy repozytorium zawiera czas, napięcie i prąd na poziomie pojedynczego ogniwa, czy tylko podsumowania mocy i czasu do odcięcia. Zweryfikować modele, zakres mocy, temperaturę, odcięcie i granicę pomiarową. Zapis o niekomercyjnym użyciu dotyczy rekordu i wymaga zachowania przy doborze zastosowania. Wynik może posłużyć jako sprawdzian metody na stałej mocy, nawet jeśli pomiary nie odpowiadają wspólnej usłudze R03.

[Publiczna lista plików wersji 1](https://data.mendeley.com/public-api/datasets/ptxpzt876r/files?folder_id=root&version=1) potwierdziła dwa oddzielne archiwa. `Figures.zip` ma 24 872 388 bajtów. `Measurement Data.zip` ma 10 418 366 bajtów, identyfikator `8f031ea1-69f8-499c-b219-36d9ac9f0606` i deklarowany SHA-256 `8922a6f25ccd6d422e2c476dc5aaf3b8b4e98bee6cbb482d2432b1c00e812fa4`. Ustalono metadane. Zawartość ZIP, pomiary i suma całego pobranego pliku pozostają niesprawdzone.

[Próba pobrania I-0044](../experiments/R03/I-0044/RESULT.md) zakończyła się HTTP 403 przed odczytem zawartości.

## NASA RW17–RW20 · Oddzielny trop stałej mocy

[Portal NASA](https://data.nasa.gov/dataset/randomized-battery-usage-5-high-temperature-right-skewed-random-walk) identyfikuje ogniwa RW17–RW20 i program starzenia losowymi prądami 0,5–5 A, z cyklami referencyjnymi. [Slajd Ames/KBR, str. 6](https://www.nasa.gov/wp-content/uploads/2024/01/predicting-maximum-temperatures-of-a-li-ionbattery-on-a-simulated-flight-profile-using-amodel-based-prognostics.pdf#page=6) nazywa model LG ICR18650S3 i pokazuje przykładowe rozładowanie przy stałych 15 W w serii Randomized Battery Usage. Z samego slajdu nie przypisuję tego przebiegu do konkretnego ogniwa RW17–RW20. Odczytano opis portalu i slajd. Nie odczytano ZIP.

[Strona zasobu ZIP](https://data.nasa.gov/dataset/randomized-battery-usage-5-high-temperature-right-skewed-random-walk/resource/01a1842e-8833-41a1-bd3a-468b22bc5d6b) jest publiczna. Wskazuje brak podglądu danych i etykietę licencji do doprecyzowania, podczas gdy portal odsyła do informacji o pracach rządu USA. Bezpośrednie otwarcie przez przegląd internetowy nie zwróciło pliku. Przed przyjęciem jako kontroli metody zweryfikować instrukcję w archiwum, warunki ponownego użycia, etykiety cykli i rzeczywisty iloczyn napięcia i prądu. Profil 15 W nie jest usługą 2,16 W.

Kontrola metadanych publicznego [adresu pobierania](https://data.nasa.gov/docs/legacy/ames/5.RW_Skewed_High_Room_Temp_DataSet_2Post.zip) potwierdziła przekierowanie do serwera plików NASA oraz HTTP 206 dla końcowego bajtu. Nagłówek podał długość 89 847 431 bajtów i ETag `9a0fabc687ae3a8d990c9d6f2f0412d4`. Próba odczytała tylko nagłówki, bez treści ZIP. Adres przekierowania zawiera tymczasowe parametry dostępu i nie jest utrwalany. ETag służy do porównania wersji odpowiedzi, niezależnie od hashy odczytanych później fragmentów.

Z katalogu i instrukcji ustalono oddzielne wpisy MAT i R dla RW17–RW20 oraz etykietę pomiaru referencyjnego. [Katalog ZIP](../experiments/R03/I-0046/RESULT.md) · [Instrukcja archiwum](../experiments/R03/I-0047/RESULT.md)

Pierwszy oznaczony przebieg RW17 obejmuje 770 próbek, od 14,9938 do 15,0042 W. Dwie metody całkowania dają około 6,404 Wh w obserwowanym przedziale. Temperatura rejestrowana podczas testu wzrosła w obrębie zakresu 25,46–49,99°C. Do porównania modelu potrzeba osobnej kalibracji, reguły nastawienia stanu początkowego i oceny wpływu temperatury. Dane nadają się jako kontrola przy 15 W po ustaleniu warunków użycia. Kwalifikacja do R03 wciąż wymaga innych pomiarów. [Audyt pierwszego przebiegu](../experiments/R03/I-0049/RESULT.md)

RW18 potwierdził protokół mocy na drugim ogniwie i dał 6,006 Wh w obserwowanym przedziale do 3,2 V. Kanał temperatury RW18 podaje jednak stałą wartość poniżej zera absolutnego. Nie należy imputować temperatury otoczenia ani przenosić zapisu z RW17. Zachować osobne decyzje o jakości danych elektrycznych i termicznych. [Audyt drugiego przebiegu](../experiments/R03/I-0050/RESULT.md)

### Prognoza czasu do odcięcia przy 15 W

Skalowanie wyniku RW17 samym ładunkiem z próby około 1 A zwiększyło błąd na odłożonym RW19 o 0,54 s. Model wykorzystujący pełną krzywą napięcia i efektywny opór zmniejszył błąd na osobnym, odłożonym RW20 z 40,32 do 21,14 s. Dopasowanie oporu osiągnęło granicę siatki, więc nie wyznaczyło fizycznej wartości parametru. Porównanie retrospektywne na wspólnych RW18–RW20 daje odpowiednio 51,79 s MAE bez korekty, 48,94 s przy skalowaniu ładunkiem i 34,49 s dla krzywej napięcia. [RW19](../experiments/R03/I-0052/RESULT.md) · [RW20](../experiments/R03/I-0053/RESULT.md) · [Porównanie wspólne](../experiments/R03/I-0054/RESULT.md)

Na szóstych cyklach tych ogniw ustalony wcześniej model napięciowy poprawił MAE względem skalowania ładunkiem o 16,82 s, ale nadal zawyżał czas o 126–161 s. Na RW18 model napięciowy był słabszy od skalowania. Rozstrzygnięcie następnego testu wymaga oddzielenia kalibracji na wcześniejszym cyklu od oceny na późniejszym. Nie wolno przypisywać błędu temperaturze ani zmianie oporu bez dodatkowej obserwacji. Wszystkie próby przy 15 W pozostają poza kryterium R03. [Późniejsze cykle](../experiments/R03/I-0055/RESULT.md)

W prognozie siódmego cyklu ponowna kalibracja na początku szóstego pogorszyła MAE do 260,2 s. Model ze stałym oporem dał 187,6 s, przeniesienie czasu poprzedniego cyklu 110,2 s, a skalowanie tego czasu zmianą ładunku 74,0 s. Dla kolejnego testu tej samej usługi i tego samego ogniwa zachować obie proste prognozy sekwencyjne. W porównaniu między ogniwami nadal zachować model napięciowy i prostą prognozę z osobnego ogniwa. Zdolność do odtworzenia początkowej części krzywej nie rozstrzyga o czasie do odcięcia. [Test kalibracji sekwencyjnej](../experiments/R03/I-0056/RESULT.md)
