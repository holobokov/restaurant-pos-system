# Widok Kuchni (autor: Kacper)

## Co działa
- Tablica KDS pod `/kitchen`: trzy kolumny „Oczekuje”, „W przygotowaniu”, „Gotowa” (D1), w każdej liczba zadań.
- Karta zadania: nazwa dania, uwagi (wyróżnione), stolik, tura, gość, sugerowany start, czas przygotowania, `#id`.
- Przyciski: „Rozpocznij” (PENDING → IN_PROGRESS), „Gotowe” (IN_PROGRESS → READY), „Cofnij” (READY → IN_PROGRESS) (D2, D4).
- W kolumnie zadania posortowane po sugerowanym starcie, najwcześniejszy na górze (D1).
- „Opóźniony start: X min” tekstem, gdy zadanie oczekuje, a start już minął (E2, G2).
- Odświeżanie co 2 s bez przeładowania strony (WPF-01).
- Błąd pobierania i błąd zmiany statusu (np. 409) pokazywane osobno; przy błędzie pobierania widać ostatni stan tablicy.
- Podczas wysyłania zmiany statusu wszystkie przyciski są zablokowane (dwuklik nie wysyła dwóch zmian).

## Jak to jest zbudowane
- `pages/kitchen/KitchenPage.tsx`: cały stan (pobieranie, odświeżanie, zmiana statusu, błędy) i układ kolumn.
- `pages/kitchen/TaskCard.tsx`: jedna karta, tylko wyświetla propsy i woła `onStatusChange`.
- `pages/kitchen/taskStatus.ts`: kolumny (polskie nazwy, kolory, przyciski) i `minutesLate()`.
- `api/tasks.ts`: `getTasks()`, `updateTaskStatus()`.
- `types/kitchenTask.ts`: typ zadania z `GET /tasks` (rozdział 4 instrukcji frontendu).

## Dane z backendu
- `GET /tasks`, `PATCH /tasks/{id}/status` z `{ "status": "..." }`.
- **Tymczasowe:** `api/tasks.ts` zwraca dane z pamięci i sprawdza te same przejścia co backend. Po scaleniu endpointów Vladyslava podmieniamy tylko ciała tych dwóch funkcji na `apiClient`.

## Decyzje
- Przycisk „Cofnij” jest, bo wymaga go WSS (D4), choć instrukcja frontendu go nie przewiduje. Backend musi dopuścić READY → IN_PROGRESS.
- Bez osobnego `TaskBoard.tsx` i `delay.ts`: kolumny to kilka linii w `KitchenPage`, a `minutesLate` jest przy statusach.

## Czego brakuje
- Podłączenie prawdziwego backendu (czeka na `/tasks`).
- Strefy, zgłaszanie problemów, wydawanie przez kelnera: poza Prototypem #1.
