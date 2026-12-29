import { Link } from 'react-router-dom'

import { AuthForm } from '@/components/auth-form'
import { supabase } from '@/lib/supabase'

async function signIn(email: string, password: string): Promise<string | null> {
  const { error } = await supabase.auth.signInWithPassword({ email, password })
  // On success the session changes, and App.tsx redirects to the home page.
  return error?.message ?? null
}

export function LoginPage() {
  return (
    <AuthForm
      title="Sign in to Document Copilot"
      submitLabel="Sign in"
      passwordAutoComplete="current-password"
      onSubmit={signIn}
      footer={
        <>
          No account yet?
          <Link to="/signup" className="text-foreground underline">
            Sign up
          </Link>
        </>
      }
    />
  )
}
