\# Case study: local lab, then a small secure app



\## Summary



I ran a known-vulnerable practice app on my own PC, recorded what each weakness can lead to, and built a separate notes app that already includes the fixes. The practice app never left localhost. The notes app is the piece I can show.



\## Lab



OWASP Juice Shop ran in Docker at http://127.0.0.1:3000. I did not scan anything outside this machine, and I did not publish the inputs used in the lab.



I picked one scoreboard title per category and wrote the impact in my own words:



| Category | Title I used | Impact I recorded | Where the fix belongs |

|---|---|---|---|

| Injection | Login Admin | A login check can be changed if the username is mixed into the query | Query parameters, not string-built SQL |

| Broken authentication | Password Strength | An unchanged, easy password lets someone sign in as that user | Reject weak and default passwords; store a hash |

| Security misconfiguration | Error Handling | A detailed error shows how the app is built | Debug off, generic error page |

| Sensitive data exposure | Confidential Document | A private file was reachable without signing in | Keep private files out of the public folder |



\## Notes app



The public project is a Flask app at http://127.0.0.1:5000. It is not a patched copy of Juice Shop.



\- Login and note queries pass values with placeholders.

\- The demo password is stored as a hash. The session cookie is HttpOnly and SameSite=Lax. Signing out clears the session.

\- The server listens on 127.0.0.1, debug is off, and a failure returns "Something went wrong." Responses set nosniff, DENY framing, no-referrer, and no-store.

\- Notes are queried by the signed-in user id. Note text is escaped before display, so a note containing HTML is shown as text.



The cookie Secure flag is off because this lab is plain HTTP on localhost. On a real HTTPS site, that flag would be on.



\## What I checked



On the running notes app I confirmed a note with HTML tags displayed as text, signing out returned me to the sign-in page, and opening /notes while signed out redirected to sign-in. A wrong password returns the same message as a wrong username. The database file, virtual environment, and demo password are gitignored.



\## What this is not



I did not exploit Juice Shop, write an exploit, or test anyone else's system. The lab notes name the weakness and the fix. They do not include steps to trigger it.

