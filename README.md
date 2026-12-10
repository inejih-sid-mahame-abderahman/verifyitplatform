# VerifyIt Django starter

## What is included
- Django-rendered frontend and server-side views
- Supabase Auth sign-up/login
- Supabase Storage upload screen (second distinct Supabase service beyond Auth)
- Optional Gemini message analysis with a clearly labelled demo fallback
- Local Django SQLite for framework sessions only; no Supabase database/history integration yet

## Feature requirement note
OTP is a method within Supabase Auth, not normally a separate Supabase product. If the event requires two distinct Supabase services, demonstrate **Auth + Storage**. Ask the organizer whether Database counts separately; don't assume OTP counts as a second service.

## Windows PowerShell setup
1. Extract the ZIP into `C:\Users\HP\OneDrive\Videos\noukchoot supbase builder day hackathon`.
2. Open PowerShell in that folder.
3. Run:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
4. Edit `.env` with the Supabase project URL and keys. Keep service-role keys private.
5. In Supabase Storage, create a **private** bucket named `verification-uploads`.
6. Run:
```powershell
python manage.py check
python manage.py migrate
python manage.py runserver
```
7. Open http://127.0.0.1:8000/

## Important
- The first version focuses on Auth + Storage. It does not yet save verification history in Supabase Database.
- Keep `.env` out of Git. Never expose service-role keys in browser code or public repositories.
- Add a Gemini API key to `.env` for AI mode. If absent/unavailable, the app explicitly labels its simple heuristic as demo fallback.
- Local development is free. No paid hosting is needed to run it on your computer.
- This is a hackathon starter, not production-hardened. Test auth confirmation settings and Storage access before presenting.
