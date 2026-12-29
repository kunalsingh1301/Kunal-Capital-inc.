import { useEffect, useState } from 'react'

import { Button } from '@/components/ui/button'
import { api } from '@/lib/api'
import { supabase } from '@/lib/supabase'

/** Placeholder until the chat pages exist. Shows that the backend recognises the user. */
export function HomePage() {
  const [message, setMessage] = useState('Checking with the backend…')

  useEffect(() => {
    const controller = new AbortController()
    api
      .get<{ email: string }>('/me', controller.signal)
      .then((user) => setMessage(`Signed in as ${user.email}`))
      .catch((error: Error) => {
        if (!controller.signal.aborted) setMessage(error.message)
      })
    return () => controller.abort()
  }, [])

  return (
    <main className="flex min-h-svh flex-col items-center justify-center gap-4">
      <h1 className="text-2xl font-semibold">Document Copilot</h1>
      <p className="text-muted-foreground">{message}</p>
      {/* "local" signs out this browser only, not the user's other devices. */}
      <Button variant="outline" onClick={() => supabase.auth.signOut({ scope: 'local' })}>
        Sign out
      </Button>
    </main>
  )
}
