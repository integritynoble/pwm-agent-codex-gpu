# pwm-agent-codex-gpu

The official OpenAI Codex agent — same as OpenAI's, full coding toolset, with
no PWM registry/moat tools but full access to the compute-provider bundle
(GPU/CPU dispatch). It runs on the shared `pwm-agent-core` runtime.

Install:

```bash
pip install pwm-agent-codex-gpu
```

Log in and run standalone:

```bash
pwm-codex-gpu login
pwm-codex-gpu
```

It also embeds into [AI4Science](https://github.com/integritynoble/AI4Science)
automatically once installed — AI4Science discovers it via the
`pwm_agent.specs` entry point, so `codex` shows up as a selectable
agent alongside the built-in modes with no extra configuration.
