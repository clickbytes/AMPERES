# Kandydaci i kryteria dalszej pracy

Stan przeglądu odpowiada etapowi 3/12. R03 czeka na pomiary porównawcze. Poniższa kolejność określa, które pytania warto sprawdzić najpierw. Osiągi materiałów pozostają nieoszacowane. [Status](../STATUS.md) · [Plan badań](../ROADMAP.md)

| Kierunek | Co można wykorzystać | Co rozstrzyga o dalszej pracy |
|---|---|---|
| DHFL z mediatorem 27S4CFL | Autorzy pokazali rozładowanie po dodaniu mediatora. W pracy występuje też osobny przebieg z mediatorem obecnym podczas ładowania, gdzie sam mediator jest elektroaktywny. | Odtworzyć bilans składu i ładunku dla poszczególnych prób. Porównanie czasowej i ciągłej mediacji wymaga tej samej dostępnej ilości obu substancji, zgodnych stanów początkowych oraz pomiaru kosztu regeneracji. |
| Pasywne połączenie dwóch modułów | Syntetyczny przypadek I-0019 pokazuje trzy składanki realizujące profil obciążenia, którego nie zrealizował żaden jednorodny wariant. | Znaleźć wspólnie osiągalne zakresy retencji, mocy i ilości energii. Wliczyć objętość oraz straty integracji i sprawdzić ten sam profil obciążenia. |
| Molekularny magazyn elektronów Gosset i in. | Opis histerezy oraz różnych ścieżek ładowania i rozładowania daje przypadek do testowania identyfikowalności grafu. | Rozróżnić konkurencyjne schematy kinetyczne i ustalić, czy dostępny jest przebieg pracy na zaciskach obejmujący powrót zapasów do stanu początkowego. |
| Norbornadien i quadricyklan | Opublikowano pomiary elektrochemiczne pary izomerów i zaproponowano sprzężenie z elektrodami po ładowaniu światłem. | Udokumentować pochodzenie energii wejściowej oraz pełny bilans elektryczny z przeciwreakcją. Do tego czasu przypadek służy do kontroli przypisywania energii właściwemu źródłu. |

[Przegląd literatury R00](../experiments/R00/I-0001/A/sources.md) · [Recenzja DHFL](../experiments/R00/I-0001/primary-check.md) · [Syntetyczny przypadek mieszany](../experiments/R02/I-0019/RESULT.md)

[Dostęp do materiałów DHFL i wymagania dla bilansu pracy](DHFL_SUPPLEMENT_LEAD.md) · [Projekt modelu skupionego napięcia pod obciążeniem](DYNAMIC_REFERENCE_MODEL_DRAFT.md)

## Granice dla dwóch modułów

Pierwsze sprawdzenie urządzenia powinno rozliczyć energię i moc na tej samej granicy. Dla usługi o stałej mocy na wyjściu $P$ w czasie $T$, zasobu obu modułów po przechowaniu $E_{\mathrm{hold}}$ oraz wspólnego toru konwersji o sprawności co najwyżej $\eta_{\max}$ warunkiem koniecznym jest $E_{\mathrm{hold}} \ge PT/\eta_{\max}$. W tym zapisie $E_{\mathrm{hold}}$ to dostępna praca elektryczna przed wspólną konwersją w J, $P$ jest w W, a $T$ w s. Jeżeli koszty pomocnicze są pobierane z tego samego zasobu, ale poza torem konwersji, do prawej strony dodać ich energię. Zasoby o innej granicy pomiaru wymagają przeliczenia przed użyciem nierówności.

Urządzenie musi też utrzymać wymaganą moc aż do odcięcia. Suma osiągalnych mocy elektrycznych modułów tuż przed końcem, ograniczona przez wspólny tor konwersji i pomniejszona o obciążenia pomocnicze na właściwej stronie granicy, musi umożliwiać dostarczenie $P$. Bilans objętości obejmuje moduły, przetwornicę, połączenia i sterowanie. Jeżeli te elementy zmniejszają dostępną objętość aktywną, oszacowanie zapasu i mocy musi użyć zmniejszonej objętości.

Obie nierówności nadają się do odrzucania niewykonalnych wariantów. Dodatni margines obu warunków nadal wymaga sprawdzenia całego przebiegu, zgodności zasobów i ograniczeń poszczególnych modułów. Dla pierwszego modelu warto porównać wspólny tor o sprawności zależnej od obciążenia z kontrolą idealną z I-0019 i zastosować te same koszty integracji do odpowiednich wariantów. Ocena ilościowa wymaga wspólnych danych o retencji, mocy i rozmiarze. [Założenia i zakres wyniku I-0019](../experiments/R02/I-0019/PROTOCOL.md)

W rodzinie syntetycznej maksymalne obciążenie idealne $q_*$ wyznacza dopuszczalny budżet strat dla proporcji modułów. Przy stałej sprawności $\eta$, udziale objętości osprzętu $v$ i poborze pomocniczym $s$ przed przetwornicą, moc wyjściowa $P$ wymaga $P/\eta+s\le(1-v)q_*$. Przeliczenie zakłada proporcjonalne zmniejszanie obu zasobów, bez współbieżnego upływu i bez zmiany ograniczeń mocy na jednostkę zasobu. Jeśli dane urządzenia łamią te założenia, trzeba porównać pełne trajektorie i te same granice strat dla wszystkich wariantów.

Spośród 48 sprawdzonych zestawów strat tylko siedem pozwoliło wykonać zadanie jednemu z trzech badanych układów mieszanych. Przewidywanie, że wystarczy 95% sprawności przy 5% narzutu objętości i poborze 0,01, nie sprawdziło się. Kolejny test wykluczył dla tego zestawu strat wszystkie proporcje w przedziale od zera do jednego na podstawie warunku mocy końcowej. Dalsza ocena wymaga danych o wspólnie osiągalnych parametrach i rzeczywistym budżecie integracji. [Próba strat I-0041](../experiments/R02/I-0041/RESULT.md) · [Ciągły zakres proporcji I-0042](../experiments/R02/I-0042/RESULT.md)

W I-0057 układ z udziałem 0,75 modułu o niższej mocy miał syntetyczną gwarancję mocy 0,413016 przy zadanej zależności sprawności od objętości. Przy niezależnych przedziałach tych samych wielkości gwarancja spadła do 0,404717. Wymaganie wynosiło 0,410. Różnica dotyczy doboru dopuszczalnych kombinacji parametrów, przy sterowaniu korzystającym ze zrealizowanej zdolności modułów. To uzasadnia zbieranie wspólnych obserwacji zamiast składania pojedynczych wartości katalogowych. [Wynik I-0057](../experiments/R02/I-0057/RESULT.md)

| Obszar | Dane z tego samego przypadku | Decyzja dla modelu |
|---|---|---|
| Moduły | Zapas pracy po tym samym czasie przechowania oraz osiągalna moc w funkcji pozostałego zapasu. Zachować identyfikator egzemplarza i warunki. | Sprawdzić zapas i moc na całej trajektorii i odsiać przypadki, których górna granica wypada poniżej wymagania. |
| Wspólny tor elektryczny | Sprawność przy faktycznym obciążeniu razem z objętością przetwornicy i zużyciem sterowania. Zaznaczyć stronę granicy, po której pobierana jest każda moc pomocnicza. | Bezpośrednio przeliczyć wymaganie terminalne na obciążenie modułów i sprawdzić, czy kombinacje strat występują jednocześnie. |
| Sterowanie i dozór | Sygnały dostępne przed przydziałem obciążenia, rozdzielczość i opóźnienie oraz pobór dodatkowego pomiaru. | Rozróżnić margines przy pełnej informacji od wykonalności przy dostępnych obserwacjach. |

## Pierwsze porównanie mechanizmu

Rozważyć cztery ramiona: zoptymalizowany układ bez mediatora, sam mediator jako kontrolę jego wkładu, układ z mediatorem stale dostępnym oraz układ z mediatorem czasowo odseparowanym. W ostatnich dwóch ramionach zachować tę samą całkowitą ilość substancji i granicę urządzenia. Dla całego porównania uzgodnić budżet ładowania, czas przechowania, profil obciążenia, odcięcie i warunki końcowe.

Do bilansu wejść należą przekroczenia granicy urządzenia związane ze sterowaniem, pompowaniem i resetem. Straty zawarte już w pomiarze pracy na wspólnych zaciskach rozlicza się jednokrotnie. Wynik należy podać wraz z niepewnością i sprawdzeniem inwentarza końcowego. Wyższe napięcie przy nieznanym wykorzystaniu ładunku nie pozwala obliczyć różnicy pracy netto. W źródle DHFL zapis równania 3 wymaga wyjaśnienia przed ilościowym odtworzeniem mechanizmu. [Kontrola równania i zakres publikacji](../experiments/R00/I-0001/primary-check.md)

| Obserwacja z publikacji DHFL | Co ogranicza w modelu | Dane potrzebne do rozstrzygnięcia |
|---|---|---|
| Rys. 2d, mediator dodany po ładowaniu | Przebieg pokazuje dostępność ścieżki rozładowania po zmianie składu. Stan mediatora w trakcie tej próby wynika z warunków jego wprowadzenia, a nie z ciągłego ładowania mieszaniny. | Czas, prąd i napięcie na wspólnej osi oraz skład przed i po dodaniu. Do oceny zamkniętego cyklu potrzebny jest również bilans powrotu mediatora do stanu wejściowego. |
| Rys. 3a–b, cykle mieszane | Łączny wynik może zawierać pracę z obu składników. | Oddzielna kontrola mediatora oraz obserwacje składu dla mieszaniny podczas ładowania i rozładowania. Ustalić, czy dany wykres odnosi się do sprawności napięciowej, czy energetycznej. |
| Rys. 3c, zmiana obciążenia w serii | Wynik dotyczy pojemności sumarycznej w dwóch częściach programu. | Osobne przebiegi dla obu części, określenie ograniczeń pomiaru i równoległy wariant o identycznym programie przed porównaniem degradacji. |
| Rys. 5, proponowana regeneracja | Proponowana ścieżka dostarcza hipotez o przepływie elektronów i przemianach w obu półogniwach. | Zbilansowane, uzasadnione reakcje oraz pomiary stanów obu stron. Liczność atomów i ładunek muszą się zgadzać na każdej krawędzi grafu. |

W porównaniu o zgodnym budżecie ładowania obliczyć całkę z mocy oddanej od początku usługi do odcięcia, a następnie odjąć wejścia pomocnicze i reset poza wspólnymi zaciskami. Pełny bilans cyklu powinien osobno raportować energię ładowania i zweryfikować odtworzenie inwentarza. Dodatnia dolna granica różnicy w pracy netto między mediacją czasową a ciągłą wspiera hipotezę dla danych warunków. Górna granica nieprzekraczająca zera wyklucza przewagę dla tego przypadku, a przedział obejmujący dodatnie i niedodatnie wartości pozostawia ją otwartą. Ustalenie tolerancji pomiaru i sposobu wyznaczenia przedziału należy do przyszłego protokołu.

## Zadania agentów i zależności

```mermaid
flowchart TD
    C["Koordynator · ustala pytanie, źródła i kryterium"] --> A["A · kwalifikacja danych referencyjnych"]
    C --> B["B · model i kontrola rachunku"]
    C --> V["C · niezależny odczyt i próba falsyfikacji"]
    A --> R{"R03 · zgodne pomiary całej usługi?"}
    B --> R
    V --> R
    R -->|Brak danych| M["Kontrole metod · LG M50T i NASA RW17"]
    R -->|Kryteria spełnione| G["R04 · zamknięte cykle na grafie"]
    C --> H["DHFL · bilans zapasu, ładunku i resetu"]
    C --> P["Dwa moduły · wspólny budżet strat"]
    G --> F["R05 · ograniczenia i warunki przewagi"]
    H --> F
    P --> F
    F --> Q{"Czy istnieje wykonalny wariant?"}
    Q -->|Tak w granicach danych| N["R06 · własności konkretnego materiału"]
    Q -->|Wykluczony lub nierozstrzygnięty| S["Zachować wynik i wskazać brakujący pomiar"]
```

W gałęzi R03 najwyższy priorytet ma pozyskanie pomiarów dla wszystkich trzech kontroli przy 2,16 W i nominalnych 25°C. W gałęzi modelu najlepiej udokumentowany jest wpływ relaksacji na odpoczynek. W badanym krótkim obciążeniu prostszy model pozostaje punktem odniesienia. W gałęzi DHFL wolno przygotować bilans źródeł i wskazać brakujące obserwacje. Zamknięte cykle rozpatruje się po przejściu wymaganych etapów. [Próby modelu](REFERENCE_METHOD_LEADS.md)

| Moment | Agent A · dane i źródła | Agent B · model | Agent C · niezależna weryfikacja |
|---|---|---|---|
| Przed zamknięciem R03 | Szuka porównywalnych śladów i przypisuje warunki każdemu przebiegowi DHFL w źródle. | Rozpisuje wymagane sygnały i jednostki dla bilansu DHFL. Wskazuje brakujące obserwacje i miejsca, w których dwa mechanizmy mogłyby dać podobny przebieg. | Sprawdza granice prób, zachowanie ładunku i przypisanie energii do zasobów na podstawie źródeł i bez korzystania z wyniku B. |
| R04–R05 po zamknięciu R03 | Zbiera wspólne ograniczenia dla mocy, retencji, strat i objętości. | Porównuje zamknięte cykle na małych grafach i wyznacza warunki konieczne dla przewagi nad kontrolami. | Odtwarza małe przypadki przez pełne przeszukiwanie i szuka kontrprzykładu z kontrolą pasywną. |
| R06 i kolejne etapy | Wiąże wymagania z właściwościami konkretnych materiałów w zgodnych warunkach. | Sprawdza, czy dane ograniczają kinetykę i potrzebę modelowania przestrzennego. | Weryfikuje zakres danych i odtworzenie przewidywań na przypadkach odłożonych. |

Koordynator odbiera osobno zapisy źródeł, model i recenzję. Przed przyjęciem wyniku rozstrzyga, czy różne próby dają się porównać w jednej granicy i czy przedział niepewności pozwala wybrać między hipotezami. [Przepływ pracy agentów](AGENT_WORKFLOW.md)

1. R03 ma pierwszeństwo. Zakwalifikować ślady P30B, wariantu wysokoenergetycznego i kontroli alternatywnej według wspólnej usługi 2,16 W przy nominalnych 25°C. Materiał HYDRA-MJ1 służy obecnie do sprawdzenia odczytu i rachunku energii z rejestratora. [Wymagania dla danych](REFERENCE_EVIDENCE_HANDOFF.md)
2. Zbudować porównanie po przejściu wymaganych etapów, zaczynając od modelu skupionego. Uwzględnić pasywną kontrolę z niezależnymi ograniczeniami mocy i retencji. I-0016 pokazuje, że taka kontrola może wykonać zadanie pominięte przez warianty przełączane w modelu. [Kontrola pasywna](../experiments/R02/I-0016/RESULT.md)
3. Rozbudować model o przestrzeń, jeśli obserwacje wskazują na ograniczenie transportu albo opis uśredniony nie wyjaśnia wyniku w granicach niepewności. Wyznaczyć wcześniej obserwację rozstrzygającą i ustalić kontrolę zbieżności.
4. Dla adaptacyjnego wyboru obserwacji zachować dokładne przeszukiwanie jako punkt odniesienia w małych przypadkach. I-0026 pokazał korzyść dla nominalnych danych syntetycznych oraz utratę gwarancji po zmianie warunków. RL rozważyć po sprawdzeniu przewagi przy takim samym budżecie i na odłożonych przypadkach. [Wynik i kontrole I-0026](../experiments/R03/I-0026/RESULT.md)
