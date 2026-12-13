import { useCallback, useEffect, useState } from 'react'
import { getErrorMessage } from '../api/client.ts'

/**
 * Loads data when the component appears on the screen.
 *
 *   const { data, error, reload } = useApiData(getMenu)
 *
 * `data` is undefined until the first load is done. Call `reload()` after you
 * change something on the backend. Pass a function defined outside of the
 * component: a new arrow function on every render would load in a loop.
 */
export function useApiData<T>(load: () => Promise<T>) {
  const [data, setData] = useState<T>()
  const [error, setError] = useState<string>()

  const reload = useCallback(
    () =>
      load().then(
        (result) => {
          setData(result)
          setError(undefined)
        },
        (e: unknown) => setError(getErrorMessage(e)),
      ),
    [load],
  )

  useEffect(() => {
    void reload()
  }, [reload])

  return { data, error, reload }
}
