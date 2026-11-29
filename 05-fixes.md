\# Fixes checked on the local notes app



Target: local Flask notes app, http://127.0.0.1:5000 only.

Juice Shop stayed in its own container and was not modified.



\- Injection: login and note queries use placeholders. A wrong password returns the same generic message as a wrong username.

\- Broken authentication: the demo password is stored as a hash. Signing out clears the session, and /notes redirects to sign-in.

\- Security misconfiguration: the app binds to 127.0.0.1, debug is off, and security headers are set. Errors do not show a stack trace.

\- Sensitive data exposure: notes are loaded only for the signed-in user. The database file is gitignored.

\- Output check: a note containing <b>hello</b> was stored and shown as text, not as HTML.



Not tested: attacks against Juice Shop, other people's systems, or anything outside this PC.

