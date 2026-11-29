\# Local vulnerability lab and secure notes app



A private lab on my own PC, plus a small notes app that includes the fixes.



Juice Shop ran only at http://127.0.0.1:3000. The notes app runs only at http://127.0.0.1:5000. Nothing was scanned outside this machine.



\## What I did



1\. Ran OWASP Juice Shop in Docker, bound to localhost.

2\. Wrote one note per category: injection, broken authentication, security misconfiguration, and sensitive data exposure. Each note records a scoreboard title, the impact, and where a fix belongs. Inputs used in the lab are not in this repo.

3\. Built a separate Flask notes app with those fixes, then checked them locally.



\## Controls in the notes app



\- Login and note queries use placeholders, so user input is data, not part of the SQL text.

\- The demo password is stored as a hash. The session cookie is HttpOnly and SameSite=Lax. Signing out clears the session.

\- The server binds to 127.0.0.1, debug is off, and errors do not return a stack trace. Responses set nosniff, DENY framing, no-referrer, and no-store.

\- Notes are loaded only for the signed-in user. Note text is escaped before it is shown.



\## Run the notes app



From `app`:



```bat

py -m venv .venv

.venv\\Scripts\\python.exe -m pip install -r requirements.txt

set DEMO\_PASSWORD=choose-a-local-password-12-chars

.venv\\Scripts\\python.exe app.py



