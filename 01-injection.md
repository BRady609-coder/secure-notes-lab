# Injection

- Scoreboard challenge title I used as the example: Login Admin
- What an attacker can change: The login check, because the username is mixed into the database query instead of being passed as data
- Impact: Someone can sign in as the administrator without the real password, then use that account's privileges
- Fix belongs in: the query layer (parameters), not in string-building the SQL
- I will not publish: the input that triggered it




