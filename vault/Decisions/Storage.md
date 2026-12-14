---
status: proposed
---
# Store the reading list in JSON

For a small single-user prototype, a plain JSON file would avoid a database dependency. Atomic writes and concurrent editing are outside the first milestone. Revisit this decision if multiple writers become a requirement.

- [Project](../Projects/Example.md)
- [Proposed checks](../Checks/Storage.md)
