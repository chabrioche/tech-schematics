# Prompt

```text
Write a design note in design-note.md for a new feature of our library loan service: a reminder
by SMS when a loan is late. Then export it to a clean PDF.
Use the tech-schematics skill for four figures, as SVG files beside the note.

Classes: the interface Notifier has send(member, text): bool. EmailNotifier (server: string,
sender: string) implements it today. The new class SmsNotifier (gateway: string, retries: int)
implements it too. LoanService (maxLoans: int, lend(member, book), remindLate()) uses one Notifier.

Tables: member (id PK, name, phone), loan (id PK, member_id FK, book_id FK, due: date),
book (id PK, title, author). The column phone is new.

Machines: a desk computer in the library runs a web browser. It talks in HTTPS to the application
server, a Linux computer that runs the loan service and the reminder job. The application server
talks in SQL to the database server, a Linux computer that runs the database.
The reminder job runs once a day.

Git: on main, the commits "Start" and "Add EmailNotifier". The branch feature/sms starts there, with
the commits "Add SmsNotifier" and "Retry a failed send". It is merged in main, and the next commit
of main has the tag v2.0.

Tests: test_sms_sent, test_sms_retry, test_email_fallback.
```

## What the agent made

- [design-note.pdf](design-note.pdf), from [design-note.md](design-note.md).
- [notifier-classes.svg](notifier-classes.svg): a class diagram, from `example-class-sensors`.
- [data-model.svg](data-model.svg): a data model, from `example-er-measurements`.
- [deployment.svg](deployment.svg): a deployment diagram, from `example-deployment-sensor-network`.
- [sms-branch.svg](sms-branch.svg): a git graph, from `example-git-feature-branch`.
