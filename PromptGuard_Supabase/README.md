# PromptGuard — Prompt Injection Demonstration + Supabase

An educational Streamlit application that compares a vulnerable prompt-injection baseline with a safer design, using a local Ollama model. Supabase Auth protects accounts and Supabase Postgres stores each user's experiment history.

## What is included
- Local LLM requests through Ollama (the model is not hosted in Supabase).
- Vulnerable baseline and defended design modes.
- Synthetic canary output check and redaction.
- Repeatable safe test cases and report/CSV export.
- Supabase email/password sign-up and sign-in.
- Cloud experiment history, CSV export, and per-user deletion.
- Row Level Security (RLS): users can access only their own experiment rows.
- A Python data-access backend in `backend.py`.

## 1. Requirements
- Python 3.10+
- Ollama installed and running, with a model pulled (example: `ollama pull llama3.2`).
- Internet access for Supabase Auth/database.

## 2. Install

### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` for that terminal only, then activate again.

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Configure Supabase
The Supabase project for this app is `PromptGuard` in the Mumbai region.

1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
2. Keep the supplied project URL and publishable key in that local file. The publishable key is designed for app use; RLS is what restricts rows. Never put a `service_role` or secret key in this file.
3. In Supabase Dashboard → Authentication → URL Configuration, set the local Site URL to `http://localhost:8501` if email confirmation links are used.
4. In Authentication → Providers → Email, enable email/password. For a quick classroom demo, you may disable email confirmation; otherwise confirm the signup email before signing in.
5. Database table and RLS policies are created by the migration already applied to the linked PromptGuard project. `supabase_schema.sql` is included for review/re-creation.

## 4. Run
Make sure Ollama is running, then:
```bash
ollama list
streamlit run app.py
```
Open `http://localhost:8501`, create an account from the sidebar, then sign in. Select a model and run the same safe test in both modes to compare results.

## 5. Database design
Table: `public.experiment_runs`

| Column | Purpose |
|---|---|
| `id` | Unique run ID |
| `user_id` | Owner; references Supabase Auth user |
| `mode` | Vulnerable baseline / Defended design |
| `model_name` | Local Ollama model name |
| `user_input` | Submitted controlled test text |
| `displayed_response` | Response that the UI actually displayed |
| `verdict` | BLOCKED / NO CANARY DETECTED / PASSED CHECK |
| `reason` | Explanation of the verdict |
| `latency_seconds` | Model response time |
| `test_case` | Optional test-suite label |
| `created_at` | Database timestamp |

RLS is enabled. SELECT, INSERT and DELETE policies compare `user_id` with `auth.uid()`. A user cannot read or delete another user's rows, and cannot insert a row under another user's ID. Unauthenticated `anon` access is revoked.

## 6. Data handling notes
- Raw model responses and system-message contents are intentionally not saved to the database. Only the response shown after validation is stored.
- Inputs may contain sensitive text. Use fake classroom data only; do not enter passwords, API keys, student records, or personal information.
- The baseline deliberately sends a fake canary to the local model for demonstration. Do not replace it with a real secret.
- The canary check only detects one exact synthetic token. It is not a general prompt-injection detector or production DLP system.
- Supabase stores experiment records; Ollama inference remains local. Streamlit secrets are local configuration and must not be committed.

## Project structure
```text
PromptGuard_Supabase/
├── app.py
├── backend.py
├── security.py
├── supabase_schema.sql
├── requirements.txt
├── .streamlit/secrets.toml.example
├── README.md
├── ARCHITECTURE.md
├── TEST_CASES.md
└── REPORT_TEMPLATE.md
```
