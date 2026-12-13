import { Link } from 'react-router'
import { PageContainer } from '../components/PageContainer.tsx'

export function NotFoundPage() {
  return (
    <PageContainer title="Nie znaleziono strony">
      <Link to="/" className="font-medium text-brand underline hover:text-brand-dark">
        Wróć na stronę główną
      </Link>
    </PageContainer>
  )
}
