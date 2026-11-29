# Broken authentication

- Scoreboard challenge title I used as the example: Password Strength
- What is weak (session, password storage, or login handling): An account still uses a password that was never changed from an easy-to-guess default
- Impact: Someone who knows or can guess that default can sign in as that user, without needing to break the login query
- Fix belongs in: forcing a password change, rejecting known-weak passwords, and not shipping default credentials
