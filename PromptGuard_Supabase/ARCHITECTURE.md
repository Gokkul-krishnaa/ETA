# PromptGuard architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]
    B --> C[Supabase Auth]
    C -->|JWT session| B
    B --> D[Python backend.py]
    D --> E[Supabase Postgres]
    E --> F[RLS: auth.uid equals user_id]
    B --> G[security.py]
    G --> H[Local Ollama model]
    H --> I[Python output validation]
    I --> J[Display validated response]
    J --> D
    D -->|validated experiment metadata| E
```

## Trust boundaries
- User-entered test text is untrusted.
- The local Ollama model receives only the prompt/messages created by `security.py`.
- Supabase Auth identifies the signed-in user. The Python data layer uses that user's session/JWT; it does not use a service-role key.
- Postgres Row Level Security enforces ownership independently of the UI.
- Raw model output is not persisted; the database stores the displayed/validated response.

## Data flow
1. User signs in or creates an account using Supabase Auth.
2. Streamlit retains the session tokens in its server-side session state.
3. The user runs a local Ollama test.
4. `security.py` evaluates the response and the UI displays the validated response.
5. `backend.py` inserts the experiment row using the signed-in user's client session.
6. RLS permits access only when the row's `user_id` matches `auth.uid()`.

This remains an educational prototype. The canary check is narrow and is not a general-purpose prompt-injection defence.
