// The browser's connection to Supabase. We use it for signing in and out only;
// all app data goes through our backend (see api.ts).
import { createClient } from '@supabase/supabase-js'

import { env } from '@/lib/env'

// One shared client: it keeps the session in the browser and renews it before it expires.
export const supabase = createClient(env.supabaseUrl, env.supabaseAnonKey)

/** The signed-in user's token, or null when signed out. */
export async function getAccessToken(): Promise<string | null> {
  // Ask every time instead of storing the token, because it changes when it's renewed.
  const { data } = await supabase.auth.getSession()
  return data.session?.access_token ?? null
}
