import { type FormEvent, type ReactNode, useState } from 'react'

import { Button } from '@/components/ui/button'
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'

interface AuthFormProps {
  title: string
  submitLabel: string
  /** Tells password managers whether to fill in a saved password or suggest a new one. */
  passwordAutoComplete: 'current-password' | 'new-password'
  minPasswordLength?: number
  /** Returns an error message to show, or null if it worked. */
  onSubmit: (email: string, password: string) => Promise<string | null>
  footer: ReactNode
}

/** The email and password form shared by the sign-in and sign-up pages. */
export function AuthForm(props: AuthFormProps) {
  const [error, setError] = useState<string | null>(null)
  const [submitting, setSubmitting] = useState(false)

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    const form = new FormData(event.currentTarget)
    setError(null)
    setSubmitting(true)
    setError(await props.onSubmit(String(form.get('email')), String(form.get('password'))))
    setSubmitting(false)
  }

  return (
    <main className="flex min-h-svh items-center justify-center p-4">
      <Card className="w-full max-w-sm">
        <CardHeader>
          <CardTitle>
            <h1>{props.title}</h1>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="flex flex-col gap-4">
            <div className="flex flex-col gap-2">
              <Label htmlFor="email">Email</Label>
              <Input id="email" name="email" type="email" autoComplete="email" required />
            </div>
            <div className="flex flex-col gap-2">
              <Label htmlFor="password">Password</Label>
              <Input
                id="password"
                name="password"
                type="password"
                autoComplete={props.passwordAutoComplete}
                minLength={props.minPasswordLength}
                required
              />
              {props.minPasswordLength && (
                <p className="text-sm text-muted-foreground">
                  At least {props.minPasswordLength} characters
                </p>
              )}
            </div>
            {error && (
              <p role="alert" className="text-sm text-destructive">
                {error}
              </p>
            )}
            <Button type="submit" disabled={submitting}>
              {submitting ? 'Please wait…' : props.submitLabel}
            </Button>
          </form>
        </CardContent>
        <CardFooter className="gap-1 text-sm text-muted-foreground">{props.footer}</CardFooter>
      </Card>
    </main>
  )
}
