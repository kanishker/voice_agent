# Agents.md Voice AI agent

# project 
Voice AI project project build with langchain, langraph and Fast apis.
it uses the tools and apis from its backend which is laravel and has a mysql database.
Read docs/SPEC.md (what and why) and docs/ACCEPTANCE.md (how we know it works)
before writing any code. docs/TASKS.md is the build order.The purpose of this application is to work as a test bed for my reseafrch thesis on AI agents secuirity.

## Stack
- Langchain, Langraph, Laravel 13 BE, mysql as the database, simple react front end as user facing app.
-whisper ai for STT and TTS
- Mysql database which can be accessed from the apis via tools.
- Work on ONE unchecked item from docs/TASKS.md at a time.
- Before editing files, reply with a plan: files to change and tests to add. Wait for approval.

Validate all request input on the server; on failure return `{ error }` with a 4xx status.
- No new dependencies without asking.
- Never hard-code secrets. Use a .env file (not committed) if one is ever needed.
- Don't change behavior outside the current task. do not edit files unless approved by user mannualy or via plan.
- Never commit any code or push any code to the repository