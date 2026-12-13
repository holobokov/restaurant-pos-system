# Widok Sali (autor: Bartek)

## Co działa
- Pobieranie katalogu dań z endpointu `GET /menu` z obsługą stanów ładowania oraz błędów sieci/serwera.
- Filtrowanie wyłącznie dostępnych dań (`isAvailable: true`) oraz grupowanie ich według kategorii.
- Wybór numeru stolika (1–8), gościa oraz tury z możliwością dynamicznego dodawania kolejnych gości i tur.
- Szkic zamówienia (koszyk): dodawanie dań, grupowanie pozycji według tury, zmiana ilości (`+`/`-`), dodawanie uwag dla kuchni oraz wyliczanie sumy zamówienia w groszach.

## Jak to jest zbudowane
- `frontend/src/pages/hall/HallPage.tsx` – główny komponent widoku `/hall`, zarządzający pobieraniem menu przez hook `useApiData(getMenu)`, wyborem stolika/gościa/tury oraz stanem szkicu.
- `frontend/src/pages/hall/MenuCatalog.tsx` – grupowanie dań według kategorii oraz wyświetlanie pustego stanu (`EmptyState`), gdy lista jest pusta.
- `frontend/src/pages/hall/DishCard.tsx` – pojedynczy przycisk reprezentujący danie w katalogu.
- `frontend/src/pages/hall/NumberPicker.tsx` – rząd przycisków do wyboru numeru stolika, gościa oraz tury.
- `frontend/src/pages/hall/useDraft.ts` – hook zarządzający pozycjami w szkicu zamówienia i przeliczaniem kwot.
- `frontend/src/pages/hall/DraftPanel.tsx` – panel boczny ze szkicem zamówienia pogrupowanym według tur, uwagami dla kuchni i przyciskami akcji.

## Dane z backendu
- `GET /menu` – pobieranie listy dostępnych dań.

## Decyzje
- Wykorzystano wspólne komponenty (`PageContainer`, `Button`, `Alert`, `EmptyState`) oraz funkcje pomocnicze (`useApiData`, `formatPrice`) zgodnie z architekturą projektu.
- Sumowanie cen odbywa się na liczbach całkowitych (w groszach), aby uniknąć błędów zaokrągleń.

## Czego brakuje
- Wysyłanie zatwierdzonego zamówienia do backendu przez `POST /orders` (`src/api/orders.ts`, `src/types/order.ts`).