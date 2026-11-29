# Security misconfiguration

- Scoreboard challenge title I used as the example: Error Handling
- What was left on that should be off: Detailed error output, so a failure shows internal detail instead of a generic message
- Impact: The extra detail can reveal how the app is built, which makes later attacks easier to aim
- Fix belongs in: config (debug off, generic error pages, no stack traces in responses)


