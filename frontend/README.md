# Frontend

React + TypeScript app for our restaurant POS project, built with Vite. Styling is Tailwind CSS, routing is React Router, HTTP is Axios.

The base of the app is ready. The views are the next step: `/hall` (Bartek) and `/kitchen` (Kacper). What each view should do, the rules we share and some tips are in `documentation/frontend/Frontend-instrukcja-Prototyp-1.pdf`. How to build the view is up to its author.

## How to run it

You need Node.js 22.22 or newer (`node -v` to check).

```bash
cd frontend
npm install
npm run dev
```

Then open http://localhost:5173. Start the backend too (see `backend/README.md`), otherwise there is no data to load.

The port has to be 5173, because the backend only accepts requests from that address (CORS). If you see `Port 5173 is already in use`, you probably have a second `npm run dev` open somewhere, so close it.

Run `npm install` again whenever somebody changes `package.json`.

## Folders

```
src/
  api/           functions that call the backend
  components/    things shared between pages (layout, buttons, messages)
  lib/           small helpers (price and time format, loading data)
  pages/
    hall/        waiter view, /sala (Bartek)
    kitchen/     KDS view, /kuchnia (Kacper)
  types/         what the JSON from the backend looks like
  router.tsx     list of all pages
  index.css      Tailwind + our colors
```

Keep components used by only one view in that view's folder (e.g. `pages/hall/DishCard.tsx`). Only move them to `components/` when both views need them. That way we don't get merge conflicts.

## Shared components

Use these instead of making your own, so both views look the same:

| Component | When |
|---|---|
| `<PageContainer title="...">` | around every page, add `wide` for full screen width |
| `<Button>` | every normal button, `variant="secondary"` for less important ones |
| `<Alert variant="success">` | message for the user, also `error` and `info` |
| `<EmptyState>` | nothing to show yet, or still loading |
| `useApiData(getMenu)` | loads data, gives you `data`, `error` and `reload` |
| `getErrorMessage(error)` | turns an error from the API into a message in Polish |
| `formatPrice("32.00")` | gives `32,00 zł` |
| `formatTime(isoDate)` | gives `18:05` |

## Calling the backend

`GET /menu` is done as an example: the type is in `types/menu.ts` and the function in `api/menu.ts`. For `/orders` and `/tasks` copy the same structure:

1. `types/order.ts`: the type, same fields as the DTO on the backend
2. `api/orders.ts`: the function, using `apiClient`
3. call that function from your page

Please don't import `axios` directly and don't write `http://localhost:8000` in components. `apiClient` already knows the address.

If your backend runs somewhere else, copy `.env.example` to `.env`, change `VITE_API_URL` and restart `npm run dev`.

Prices come as strings (`"32.00"`), because the backend uses `Decimal`. Convert with `Number(item.grossPrice)` before you calculate anything, otherwise `+` will glue the strings together.

If you see "Brak połączenia z serwerem." but the backend is running, look at the backend terminal. An exception in an endpoint looks the same in the browser as no connection, because such a response has no CORS headers.

## Adding a new page

1. create the component in `pages/` and wrap it in `<PageContainer title="...">`
2. add a line in `router.tsx`
3. if it should be in the navigation, add it to `navItems` in `components/AppLayout.tsx`

For the main color use `bg-brand` / `text-brand` (defined in `index.css`). Text visible to the user is in Polish, code and comments are in English.

## Before you commit

```bash
npm run format
npm run lint
npm run build
```

`format` fixes the code style for you, `build` also checks the types. If all three are fine, commit.

Describe what you did in the same commit: the waiter view in `documentation/frontend/widok-sali.md`, the KDS view in `documentation/frontend/widok-kuchni.md`. A short template is in the PDF, chapter 3. Commit from the main folder of the repo, because `git add .` inside `frontend/` skips `documentation/`.
