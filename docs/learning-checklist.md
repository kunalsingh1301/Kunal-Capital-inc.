# Learning checklist

Topics from the work done so far (Phases 0 and 1, plus the frontend setup). ⭐ = learn first.

Tick a topic only when you can answer its question out loud, without notes. To tick, change `[ ]` to `[x]`.

## Day 1: How the data is stored

- [x] ⭐ **Tables and keys** ([models](../backend/app/database/models/)): How are users, threads, messages and citations connected?
- [ ] ⭐ **SQLAlchemy** ([chat_thread.py](../backend/app/database/models/chat_thread.py)): Why define tables as Python classes instead of writing SQL?
- [ ] ⭐ **Alembic migrations** ([first migration](../backend/alembic/versions/bbf2558eac49_create_initial_tables.py)): What is a migration, and why review a generated one?
- [ ] **Constraints and cascades** ([message_citation.py](../backend/app/database/models/message_citation.py)): Why can't a cited chunk be deleted?

## Day 2: Keeping data safe

- [ ] ⭐ **Row-level security** ([first migration](../backend/alembic/versions/bbf2558eac49_create_initial_tables.py)): How does Postgres stop one analyst reading another's chats?
- [ ] ⭐ **User client vs service client** ([supabase.py](../backend/app/database/supabase.py)): When do you use each, and what is the risk of the service client?
- [x] **Secrets** ([.env.example](../backend/.env.example)): Why is `.env` kept out of git, and why did an `@` in a password break the connection?

## Day 3: Search foundations

- [ ] ⭐ **pgvector and embeddings** ([document_chunk.py](../backend/app/database/models/document_chunk.py)): What is an embedding, and why store it in Postgres?
- [ ] **Full-text search** (same file): What does `search_vector` find that an embedding might miss?
- [ ] **Indexes** (same file): What do B-tree, GIN and HNSW indexes each speed up?

## Day 4: Backend

- [x] ⭐ **FastAPI** ([main.py](../backend/app/main.py)): What happens when a request reaches `/health`?
- [x] ⭐ **Settings** ([config.py](../backend/app/config.py)): Why should the app stop at startup if a setting is missing?
- [x] **Validators and decorators** (same file): How does `ALLOWED_ORIGINS` become a list?
- [x] **CORS** ([main.py](../backend/app/main.py)): What does CORS protect against, and what doesn't it do?
- [x] **async / await** ([supabase.py](../backend/app/database/supabase.py)): Why does async help an API that waits on a database?

## Day 5: Frontend and tools

- [x] **Vite, Tailwind and shadcn** ([vite.config.ts](../frontend/vite.config.ts)): What does each one do?
- [x] **React components** ([App.tsx](../frontend/src/App.tsx)): What is a component, and what does it return?
- [x] **Import aliases** ([tsconfig.app.json](../frontend/tsconfig.app.json)): What does `@/` point to, and why use it?
- [x] ⭐ **Git**: What is the difference between a commit, a push and a remote?
- [ ] **Environments and lockfiles** ([backend README](../backend/README.md)): What do `.venv` and `uv.lock` each do?

## Day 6: Interview practice

- [ ] ⭐ **Debugging story** ([error log](error-log.md)): Explain one bug in two minutes: the problem, the cause and the fix.
- [ ] ⭐ **Project pitch**: Explain in one minute what Document Copilot is for, what is built, and what is still planned.
- [ ] Answer every ⭐ question again without notes.

## Questions to ask

Write down anything that's unclear, and tick it off once it's answered.

- [ ] 
