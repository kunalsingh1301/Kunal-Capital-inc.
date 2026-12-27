# Error log

Problems hit while building this project, and how each was solved. Newest first.

To add one, copy this to the top of the list. Never paste passwords, keys, or full connection strings here.

```text
## YYYY-MM-DD: Short title
- **Where:** command or file
- **Error:** the key line of the message
- **Cause:** why it happened
- **Fix:** what solved it
- **Status:** Solved, or what's still open
```

---

## 2026-12-27: `pnpm lint` fails on shadcn's button

- **Where:** `frontend/src/components/ui/button.tsx`
- **Error:** `Fast refresh only works when a file only exports components`
- **Cause:** shadcn's generated files also export style helpers, which this lint rule doesn't allow.
- **Fix:** Turned the rule off for `src/components/ui/` only, in `eslint.config.js`.
- **Status:** Solved

## 2026-12-27: pnpm wasn't enforcing the 7-day package age rule

- **Where:** `frontend/`, found while fixing the shadcn error below
- **Error:** None at first. Once the rule was on: `versions do not meet the minimumReleaseAge constraint`
- **Cause:** pnpm 12 ignores `minimum-release-age` in `.npmrc`, so some packages only 3–6 days old had been installed.
- **Fix:** Set `minimumReleaseAge: 10080` in `pnpm-workspace.yaml`, lowered `vite` to 8.4.4 and `@supabase/supabase-js` to 2.120.1, and rebuilt `pnpm-lock.yaml`.
- **Status:** Solved. If an install is blocked by this rule, use a slightly older version instead of turning the rule off.

## 2026-12-27: `shadcn init` fails its Tailwind and import alias checks

- **Where:** `pnpm dlx shadcn@latest init` in `frontend/`
- **Error:** `No Tailwind CSS configuration found` and `Could not find valid path aliases`
- **Cause:** Tailwind was installed but not connected to Vite, and the `@/` import alias didn't exist. The setup guide had left out both steps.
- **Fix:** Added the Tailwind plugin and alias support to `vite.config.ts`, the `@/*` path to both `tsconfig.json` and `tsconfig.app.json`, and `@import "tailwindcss";` to `src/index.css`. Added the steps to the [frontend setup guide](guides/frontend-setup.md).
- **Status:** Solved

## 2026-12-27: Database host can't be found

- **Where:** Any connection using `DATABASE_URL`
- **Error:** `failed to resolve host`
- **Cause:** The database password contained `@`, which also marks where the host starts in the URL.
- **Fix:** Use a password with only letters and numbers, or URL-encode it (`@` becomes `%40`).
- **Status:** Solved

## 2026-12-27: Push to the new GitHub repo fails

- **Where:** `git push -u capital main`
- **Error:** `Repository not found`
- **Cause:** The `capital` remote had a different name from the actual repo, `Kunal-Capital-inc.` (the final dot is part of the name).
- **Fix:** `git remote set-url capital https://github.com/kunalsingh1301/Kunal-Capital-inc..git`
- **Status:** Solved

## 2026-12-27: VS Code warns that imports can't be resolved

- **Where:** `backend/app/main.py` in the editor
- **Error:** `Import "fastapi" could not be resolved` (Pylance)
- **Cause:** VS Code was using a different Python from the project's.
- **Fix:** Run **Python: Select Interpreter** and choose `backend/.venv/bin/python`.
- **Status:** Fix given; not confirmed

## 2026-12-27: `uv sync` rejects the virtual environment

- **Where:** `uv sync` in `backend/`, after moving the project folder and back
- **Error:** `not a valid Python environment (no Python executable was found)`
- **Cause:** `.venv` had been deleted, but Finder left a folder behind containing only a `.DS_Store` file.
- **Fix:** Deleted that leftover folder and ran `uv sync` again.
- **Status:** Solved. `.venv` is now a link, so see the next entry before deleting it.

## 2026-12-27: `No module named 'app'`

- **Where:** `python app/main.py` and the VS Code run button
- **Error:** `ModuleNotFoundError: No module named 'app'`
- **Cause:** Two problems. The backend wasn't installed as a package. Once it was, macOS kept hiding the `.pth` file that tells Python where `app` is, and Python skips hidden `.pth` files. iCloud syncing the Desktop folder is the likely reason, but that isn't confirmed.
- **Fix:** Added `[build-system]` to `backend/pyproject.toml`, then moved the environment to `~/.venvs/document-copilot-backend` and linked it from `backend/.venv`.
- **Status:** Solved. Don't delete the `backend/.venv` link, or the problem may come back.
