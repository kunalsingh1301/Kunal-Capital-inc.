import { BrowserRouter, Navigate, Outlet, Route, Routes } from 'react-router-dom'

import { useSession } from '@/lib/use-session'
import { HomePage } from '@/pages/home'
import { LoginPage } from '@/pages/login'
import { SignupPage } from '@/pages/signup'

export default function App() {
  const session = useSession()
  // Still loading: showing nothing avoids flashing the login page at signed-in users.
  if (session === undefined) return null

  return (
    <BrowserRouter>
      <Routes>
        {/* Signed-out pages. Signed-in users are sent home. */}
        <Route element={session ? <Navigate to="/" replace /> : <Outlet />}>
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />
        </Route>

        {/* Protected pages. Signed-out users are sent to the login page.
            This is for convenience: the backend's 401 is what protects the data. */}
        <Route element={session ? <Outlet /> : <Navigate to="/login" replace />}>
          <Route path="/" element={<HomePage />} />
        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  )
}
