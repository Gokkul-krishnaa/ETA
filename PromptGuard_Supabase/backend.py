"""Supabase data-access layer for PromptGuard. Uses the signed-in user's JWT so RLS applies."""
from __future__ import annotations

from typing import Any
from supabase import Client, create_client


def create_supabase_client(url: str, publishable_key: str) -> Client:
    if not url or not publishable_key:
        raise RuntimeError("Supabase URL or publishable key is missing. Configure .streamlit/secrets.toml.")
    return create_client(url, publishable_key)


def restore_session(client: Client, access_token: str, refresh_token: str):
    """Restore the Streamlit user's Supabase Auth session; RLS remains active."""
    return client.auth.set_session(access_token, refresh_token)


def sign_up(client: Client, email: str, password: str):
    return client.auth.sign_up({"email": email, "password": password})


def sign_in(client: Client, email: str, password: str):
    return client.auth.sign_in_with_password({"email": email, "password": password})


def sign_out(client: Client) -> None:
    client.auth.sign_out()


def save_experiment(client: Client, user_id: str, result: dict[str, Any], test_case: str | None = None):
    """Store only the user-visible response, never raw model output or message/system prompts."""
    row = {
        "user_id": user_id,
        "mode": result["mode"],
        "model_name": result["model"],
        "user_input": result["input"],
        "displayed_response": result["response"],
        "verdict": result["verdict"],
        "reason": result["reason"],
        "latency_seconds": float(result["latency"]),
        "test_case": test_case,
    }
    return client.table("experiment_runs").insert(row).execute()


def load_experiments(client: Client, limit: int = 200):
    return (client.table("experiment_runs")
            .select("id, mode, model_name, user_input, displayed_response, verdict, reason, latency_seconds, test_case, created_at")
            .order("created_at", desc=True).limit(limit).execute()).data


def delete_experiment(client: Client, run_id: str):
    return client.table("experiment_runs").delete().eq("id", run_id).execute()
