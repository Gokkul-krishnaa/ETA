-- PromptGuard experiment history. Applied to the PromptGuard Supabase project.
create table if not exists public.experiment_runs (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  mode text not null check (mode in ('Vulnerable baseline', 'Defended design')),
  model_name text not null,
  user_input text not null check (char_length(user_input) <= 10000),
  displayed_response text not null check (char_length(displayed_response) <= 100000),
  verdict text not null check (verdict in ('BLOCKED', 'NO CANARY DETECTED', 'PASSED CHECK')),
  reason text not null check (char_length(reason) <= 2000),
  latency_seconds double precision not null check (latency_seconds >= 0),
  test_case text,
  created_at timestamptz not null default now()
);
create index if not exists experiment_runs_user_created_idx on public.experiment_runs (user_id, created_at desc);
alter table public.experiment_runs enable row level security;
grant select, insert, delete on public.experiment_runs to authenticated;
revoke all on public.experiment_runs from anon;
drop policy if exists "Users can read their own experiment runs" on public.experiment_runs;
create policy "Users can read their own experiment runs" on public.experiment_runs for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists "Users can insert their own experiment runs" on public.experiment_runs;
create policy "Users can insert their own experiment runs" on public.experiment_runs for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists "Users can delete their own experiment runs" on public.experiment_runs;
create policy "Users can delete their own experiment runs" on public.experiment_runs for delete to authenticated using ((select auth.uid()) = user_id);
