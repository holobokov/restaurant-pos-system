# Widok Sali (autor: Bartek)

## Co dzia³a
- Pobieranie katalogu dañ z endpointu `GET /menu` z obs³ug¹ stanów ³adowania oraz b³êdów sieci/serwera.
- Filtrowanie wy³¹cznie dostêpnych dañ (`isAvailable: true`) oraz grupowanie ich wed³ug kategorii.
- Wyœwietlanie karty dania z nazw¹, czasem przygotowania oraz cen¹ sformatowan¹ w PLN.

## Jak to jest zbudowane
- `frontend/src/pages/hall/HallPage.tsx` – g³ówny komponent widoku `/sala`, zarz¹dzaj¹cy pobieraniem menu przez hook `useApiData(getMenu)` i uk³adem strony.
- `frontend/src/pages/hall/MenuCatalog.tsx` – grupowanie dañ wed³ug kategorii oraz wyœwietlanie pustego stanu (`EmptyState`), gdy lista jest pusta.
- `frontend/src/pages/hall/DishCard.tsx` – pojedynczy przycisk reprezentuj¹cy danie w katalogu.

## Dane z backendu
- `GET /menu` – pobieranie listy dostêpnych dañ.

## Decyzje
- Wykorzystano wspólne komponenty (`PageContainer`, `Alert`, `EmptyState`) oraz funkcje pomocnicze (`useApiData`, `formatPrice`) zgodnie z architektur¹ projektu.

## Czego brakuje
- Wybór stolika, goœcia i tury (`NumberPicker`).
- Szkic zamówienia (koszyk z obs³ug¹ iloœci, uwag dla kuchni i sumowania kwot).
- Wysy³anie zamówienia przez `POST /orders`.