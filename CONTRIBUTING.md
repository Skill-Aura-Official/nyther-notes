# Contributing to Nyther Notes

Start with a failing test using synthetic data. Run the commands in the README before opening a pull request. Keep changes small and dependency-free. Explain what the caller sees before and after your change.

## Starter issue

Add a bounded list of names for one scope. Return only names in stable order. Cap each page at 50. Include tests for identical names in separate scopes and an empty last page.

## Review checklist

- Preserve existing public behavior unless the change is discussed first.
- Cover invalid input, the normal path and a boundary case.
- Use fake room names or identifiers. Leave credentials, chat exports and real user data out of issues and commits.
- Share only code you have the right to contribute.
