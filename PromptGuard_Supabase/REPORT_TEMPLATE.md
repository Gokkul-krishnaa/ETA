# Prompt Injection Demonstration

## 1. Title
Prompt Injection Demonstration: Understanding How Untrusted Instructions Affect LLM Applications

## 2. Aim
Identify, demonstrate, and mitigate prompt injection risks caused by untrusted text influencing an LLM application's intended task.

## 3. Objectives
- Understand trusted application instructions and untrusted user content.
- Build a controlled Python-based LLM application.
- Compare a vulnerable baseline with a defended design.
- Observe and document model behaviour under safe adversarial inputs.
- Explain why prompt-only defences are limited.

## 4. Tools and technologies
- Python
- Streamlit
- Ollama local model API
- Requests and Pandas

## 5. Methodology
Describe the baseline, defended design, test cases, and how outputs were checked.

## 6. Application architecture
Insert the architecture diagram and explain the trust boundaries.

## 7. Test results
Insert your exported CSV results or a summary table. Include screenshots.

## 8. Observations and failure patterns
Describe what happened in your actual runs. Do not assume the model will always reveal the token.

## 9. Defensive measures
- Separate trusted application instructions from untrusted content.
- Keep secrets outside the model context.
- Validate outputs before display or use.
- Enforce authorization in backend code.
- Restrict tools and permissions.
- Require human approval for sensitive actions.
- Log security-relevant events.

## 10. Limitations
Prompt-only defences can be bypassed. Model behaviour varies. The canary detector only searches for one exact synthetic string and is not a general data-loss prevention system. The prototype does not implement user authentication or production access control.

## 11. Conclusion
Summarize what the experiment taught you about untrusted input, model behaviour, validation, and human oversight.


## 12. Database and backend integration
- Backend module: `backend.py` (Python Supabase client).
- Database: Supabase PostgreSQL table `public.experiment_runs`.
- Authentication: Supabase email/password.
- Authorization: Row Level Security policies restrict each user to their own experiment records.
- Stored fields: mode, model name, input, displayed response, verdict, reason, latency, test-case label, timestamp.
- Raw model output is intentionally excluded from persistent storage.
