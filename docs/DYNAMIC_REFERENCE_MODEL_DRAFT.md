# Skupiony model napięcia pod obciążeniem

Projekt testu metody poza oceną R03. [Wymagania R03](BENCHMARK.md) · [Wyniki GITT](REFERENCE_METHOD_LEADS.md)

Niech $I$ oznacza prąd rozładowania w A, $q$ oddany ładunek w Ah, a $p$ opóźniony spadek polaryzacyjny w V. Funkcja $U(q,T)$ opisuje napięcie równowagowe. Równania modelu to $dq/dt=I/3600$, $dp/dt=(R_1 I-p)/\tau$ oraz $V=U(q,T)-R_0 I-p$. Opory są w Ω, a $\tau$ w s.

Dla stałego prądu przez $h$ sekund dokładna aktualizacja to $p(t+h)=R_1 I+(p(t)-R_1 I)\exp(-h/\tau)$. Przy zerowym prądzie stan zanika wykładniczo. Wartość 80 s z wcześniejszej próby może być punktem siatki parametrów. Jej bezpośrednie użycie do przewidywania napięcia pod obciążeniem wymaga sprawdzenia.

| Wielkość | Informacja potrzebna przed oceną |
|---|---|
| $U(q,T)$ i stan początkowy | Zgodne kondycjonowanie, pomiary po odpoczynku i wspólna skala ładunku. Napięcie po skończonym odpoczynku może zachować składową polaryzacji. |
| $R_0$ | Próbki wokół zmiany prądu i znana rozdzielczość czasowa. Skok między zapisanymi próbkami może już obejmować szybką relaksację. |
| $R_1$ i $\tau$ | Kilka czasów lub amplitud impulsu oraz obserwacja pod obciążeniem i po jego zdjęciu. Dla jednego krótkiego impulsu szczególnie słabo rozdziela się $R_1$ od $\tau$. |
| $p(t_0)$ | Zmierzona historia prądu przed początkiem ocenianego fragmentu lub zweryfikowany warunek odpoczynku. Oszacowanie z późniejszego napięcia przeciekałoby do oceny. |

Model bez pamięci używa wspólnej krzywej $U$ i członu $R_0 I$. Porównanie sprawdza wtedy wartość predykcyjną stanu $p$. Porównanie z modelem termicznym wymaga jawnego określenia dostępnych sygnałów. Można dopuścić mierzoną temperaturę do obu modeli albo wyznaczać ją z historii prądu i warunku termicznego zadanego przed testem. [Zakres próby na E](../experiments/R03/I-0038/RESULT.md)

Przed danymi pomiarowymi użyć prostokątnego profilu ze skokiem i odpoczynkiem. Porównać dokładną aktualizację z niezależnym całkowaniem numerycznym. Sprawdzić ciągłość stanu $p$, skok napięcia $-R_0\Delta I$ i rachunek energii gałęzi polaryzacji. Próba pomiarowa ocenia napięcie od początku odłożonego profilu, przed dostrojeniem czegokolwiek na jego próbkach. Raportuje błąd pod obciążeniem i w odpoczynku oddzielnie. Walidacja pracy przy stałej mocy wymaga potem osobnego śladu spełniającego warunki usługi.

W I-0039 porównano rozwiązanie dokładne z RK4 dla syntetycznego profilu. Błędy ledgera przy kroku 0,5 s były mniejsze niż 4 × 10⁻¹⁰ J, a wpływ początkowej polaryzacji zanikał zgodnie z równaniem. Wynik weryfikuje ograniczony przypadek numeryczny. Kolejną przeszkodą jest dobranie pomiarów, które przed oceną ograniczą napięcie równowagowe, polaryzację i warunek termiczny. [Wynik I-0039](../experiments/R02/I-0039/RESULT.md)

W I-0040 sprawdzono lokalny model dla 1–60 s obciążenia, z kotwicą napięcia przed impulsem. Na osobnym ogniwie F człon wykładniczy zmniejszył średni błąd z 9,85 do 9,29 mV. Poprawa 0,56 mV była poniżej ustalonego progu 5 mV. Dopasowanie na D wybrało najkrótszy dopuszczony czas, 10 s. Dla tego zastosowania punktem odniesienia pozostaje model z oporem i dryfem zależnym od oddanego ładunku. Korzyść z wykładnika w odpoczynku daje podstawę do dalszych testów w odpoczynku lub po zmianach mocy. Dane z impulsów o jednej amplitudzie nie rozstrzygają identyfikacji parametrów ani potrzeby modelu przestrzennego. [Wynik I-0040](../experiments/R03/I-0040/RESULT.md)
