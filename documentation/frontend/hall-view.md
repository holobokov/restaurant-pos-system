# Widok Sali (autor: Bartek)

## Co działa
- Pobieranie katalogu dań z endpointu `GET /menu` z obsługą stanów ładowania oraz błędów sieci/serwera.
- Filtrowanie wyłącznie dostępnych dań (`isAvailable: true`) oraz grupowanie ich według kategorii.
- Wyświetlanie karty dania z nazwą, czasem przygotowania oraz ceną sformatowaną w PLN.

## Jak to jest zbudowane
- `frontend/src/pages/hall/HallPage.tsx` – główny komponent widoku `/sala`, zarządzający pobieraniem menu przez hook `useApiData(getMenu)` i układem strony.
- `frontend/src/pages/hall/MenuCatalog.tsx` – grupowanie dań według kategorii oraz wyświetlanie pustego stanu (`EmptyState`), gdy lista jest pusta.
- `frontend/src/pages/hall/DishCard.tsx` – pojedynczy przycisk reprezentujący danie w katalogu.

## Dane z backendu
- `GET /menu` – pobieranie listy dostępnych dań.

## Decyzje
- Wykorzystano wspólne komponenty (`PageContainer`, `Alert`, `EmptyState`) oraz funkcje pomocnicze (`useApiData`, `formatPrice`) zgodnie z architekturą projektu.

## Czego brakuje
- Wybór stolika, gościa i tury (`NumberPicker`).
- Szkic zamówienia (koszyk z obsługą ilości, uwag dla kuchni i sumowania kwot).
- Wysyłanie zamówienia przez `POST /orders`.