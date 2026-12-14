# Widok Sali (autor: Bartek)

## Co działa
- Pobieranie katalogu dań z endpointu `GET /menu` z obsługą stanów ładowania oraz błędów sieci/serwera.
- Filtrowanie wyłącznie dostępnych dań (`isAvailable: true`) oraz grupowanie ich według kategorii.
- Wybór numeru stolika (1–8), gościa oraz tury z możliwością dynamicznego dodawania kolejnych gości i tur.
- Szkic zamówienia (koszyk): dodawanie dań, grupowanie pozycji według tury, zmiana ilości (`+`/`-`), dodawanie uwag dla kuchni oraz wyliczanie sumy zamówienia w groszach.
- Zatwierdzanie zamówienia (`POST /orders`): każda tura wysyłana jest jako osobne zapytanie; po wysłaniu tura jest usuwana ze szkicu, a w przypadku błędu niewysłane tury pozostają w koszyku.

## Jak to jest zbudowane
- `frontend/src/pages/hall/HallPage.tsx` – główny komponent widoku `/hall`, łączący pobieranie menu, wybór stolika/gościa/tury, stan szkicu oraz wysyłkę zamówienia.
- `frontend/src/pages/hall/MenuCatalog.tsx` i `DishCard.tsx` – katalog dostępnych dań pogrupowany według kategorii.
- `frontend/src/pages/hall/NumberPicker.tsx` – rząd przycisków do wyboru numeru stolika, gościa oraz tury.
- `frontend/src/pages/hall/useDraft.ts` – hook zarządzający pozycjami w szkicu zamówienia i przeliczaniem kwot.
- `frontend/src/pages/hall/DraftPanel.tsx` – panel boczny ze szkicem zamówienia pogrupowanym według tur, uwagami dla kuchni i przyciskami akcji.
- `frontend/src/api/orders.ts` i `frontend/src/types/order.ts` – typy oraz funkcja wysyłająca zamówienie do backendu.

## Dane z backendu
- `GET /menu` – pobieranie listy dostępnych dań.
- `POST /orders` – wysyłanie zatwierdzonej tury zamówienia dla wybranego stolika.

## Decyzje
- Wykorzystano wyłącznie wspólne komponenty (`PageContainer`, `Button`, `Alert`, `EmptyState`), funkcje pomocnicze (`useApiData`, `formatPrice`, `getErrorMessage`) oraz `apiClient` zgodnie z architekturą projektu.
- Sumowanie cen odbywa się na liczbach całkowitych (w groszach), aby uniknąć błędów zaokrągleń.

## Czego brakuje
- Opcjonalny filtr kategorii nad menu oraz przycisk szybkiego przejścia do szkicu na urządzeniach mobilnych (poza zakresem podstawowym Prototypu #1).