# AMPERES · Podsumowanie iteracji badawczej

Stan naukowy to **3/12 przyjętych etapów**. Najwyższy priorytet ma pozyskanie pomiarów P30B, kontroli wysokoenergetycznej i alternatywnej dla pełnej usługi 2,16 W przy nominalnych 25°C. Publiczne źródła P30B sprawdzone w tej iteracji prowadzą do charakterystyk katalogowych, danych pakietu albo digitalizacji krzywych stałoprądowych. Brakuje dopasowanego przebiegu wraz z warunkami, granicą pomiaru i prawem ponownego użycia. [STATUS](../STATUS.md) · [Dane wymagane do R03](REFERENCE_EVIDENCE_HANDOFF.md) · [Odczyt katalogu P30B](../experiments/R03/I-0029/CATALOGUE_FOLLOWUP.md)

| Kierunek | Co zmieniło decyzję | Następna praca |
|---|---|---|
| DHFL i 27S4CFL | To pierwszy przypadek do odtworzenia mechanizmu. Publikacja pokazuje efekt mediatora, a zawartość dodatku pozostaje niedostępna w dotychczasowych próbach. | Powiązać osobne próby z inwentarzem, ładunkiem i pracą. Dla tej samej mieszaniny porównać mediację czasową z ciągłą, wliczając reset. |
| Pasywne dwa moduły | Sam wybór proporcji nie zapewnia przewagi przy badanych stratach. Ciągłe maksimum syntetyczne wynosi 0,44307 idealnie i 0,39037 po uwzględnieniu przykładowego narzutu, przy celu 0,410. | Najpierw pozyskać wspólnie osiągalne parametry retencji, mocy, objętości i strat. |
| Model skupiony ogniwa | Relaksacja poprawiła prognozę odpoczynku na nowym ogniwie LG M50T, z 40,7 do 14,8 mV MAE. Pod obciążeniem dodatkowy stan dał poprawę 0,56 mV wobec przewidywanych co najmniej 5 mV. | Zachować prosty model pod obciążeniem jako kontrolę. Dodać stany i parametry, gdy test wykaże korzyść dla konkretnego profilu. |
| Kontrola modelu przy stałej mocy | NASA RW17 i RW18 dostarczają zmierzone przebiegi blisko 15 W, z pracą 6,404 i 6,006 Wh. Kanał temperatury RW18 jest niewiarygodny. | Oddzielić kalibrację od odtwarzania przebiegu i rozliczać stan początkowy, temperaturę oraz odcięcie. |

[DHFL](DHFL_SUPPLEMENT_LEAD.md) · [Granica obciążenia](../experiments/R02/I-0043/RESULT.md) · [Relaksacja na E](../experiments/R03/I-0038/RESULT.md) · [Wynik pod obciążeniem na F](../experiments/R03/I-0040/RESULT.md) · [Porównanie NASA](../experiments/R03/I-0050/RESULT.md)

## Kolejność prac

1. Agent danych kwalifikuje pomiary R03. Recenzent powtarza kwalifikację ze źródeł. R04 rozpoczyna się po zamknięciu R03.
2. Agent modelu utrzymuje model skupiony i kontrole zachowania energii. W międzyczasie zespół może przygotować graf DHFL, wskazać brakujące obserwacje i badać metody na już dostępnych danych.
3. Przejście do modelu przestrzennego wymaga wskazania gradientu lub ograniczenia transportowego wpływającego na przewidywany wynik. Uczenie ze wzmacnianiem pozostaje opcją do porównania po ustaleniu modelu i kontroli ze stałym harmonogramem oraz dokładnym przeszukiwaniem małych przypadków.

[Przegląd kandydatów i schemat delegowania](CANDIDATE_REVIEW.md) · [Przepływ pracy agentów](AGENT_WORKFLOW.md)

## Odtwarzalność i stan dowodów

Kontrola archiwum zestawia zapisane wyniki i zachowane niepowodzenia z ich logami. Procedura offline odtwarza 16 prób obliczeniowych z plików zapisanych w Git. Obie kontrole dotyczą spójności i odtwarzalności. Przyjęcie etapu naukowego dodatkowo wymaga odpowiednich danych i niezależnej recenzji. [Kontrola nowszych wyników](../research/check_iteration_results.py) · [Odtworzenie syntetyczne](../research/replay_synthetic.py)
