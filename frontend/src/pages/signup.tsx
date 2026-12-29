import { useState } from 'react'
import { Link } from 'react-router-dom'

import { AuthForm } from '@/components/auth-form'
import { supabase } from '@/lib/supabase'

export function SignupPage() {
  const [confirmationEmail, setConfirmationEmail] = useState<string | null>(null)

  async function signUp(email: string, password: string): Promise<string | null> {
    const { data, error } = await supabase.auth.signUp({ email, password })
    if (error) return error.message
    // No session means Supabase wants the email address confirmed first. Otherwise the
    // user is now signed in, and App.tsx redirects to the home page.
    if (!data.session) setConfirmationEmail(email)
    return null
  }

  if (confirmationEmail) {
    return (
      <main className="flex min-h-svh flex-col items-center justify-center gap-2 p-4 text-center">
        <h1 className="text-xl font-semibold">Check your email</h1>
        <p className="text-muted-foreground">
          If {confirmationEmail} is new here, we've sent it a link to finish signing up.
        </p>
        <Link to="/login" className="underline">
          Back to sign in
        </Link>
      </main>
    )
  }

  return (
    <AuthForm
      title="Create your account"
      submitLabel="Sign up"
      passwordAutoComplete="new-password"
      minPasswordLength={8}
      onSubmit={signUp}
      footer={
        <>
          Already have an account?
          <Link to="/login" className="text-foreground underline">
            Sign in
          </Link>
        </>
      }
    />
  )
}
