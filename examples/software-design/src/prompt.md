# Prompt

```text
Write a design note in src/design-note.md for a new feature of our library loan service: a reminder
by SMS when a loan is late. Then export it to a clean PDF beside the src folder.
Write it as an internal note: a memo head (note DN-031, from the backend team, to the library software team
and operations, 2026-12-02, a proposal for review), a summary and the decisions to review first,
then numbered sections, and a caption for each figure and each table.
Use the tech-schematics skill for four figures, as SVG files in the same folder.

Classes: the interface Notifier has send(member, text): bool. EmailNotifier (server: string,
sender: string) implements it today. The new class SmsNotifier (gateway: string, retries: int)
implements it too. LoanService (maxLoans: int, lend(member, book), remindLate()) uses one Notifier.

Retries: SmsNotifier tries a failed send again, 3 times at most. It waits 2 s before the first retry,
and two times longer before each next one. The gateway fails about one send in ten. Give the longest wait
and the probability of a lost reminder for 0 to 3 retries, with the equations.

Tables: member (id PK, name, phone), loan (id PK, member_id FK, book_id FK, due: date),
book (id PK, title, author). The column phone is new. A member without a phone number gets an email, as before.
A loan is late when its due date is before today.

Machines: a desk computer in the library runs a web browser. It talks in HTTPS to the application
server, a Linux computer that runs the loan service and the reminder job. The application server
talks in SQL to the database server, a Linux computer that runs the database.
The reminder job runs once a day.

Git: on main, the commits "Start" and "Add EmailNotifier". The branch feature/sms starts there, with
the commits "Add SmsNotifier" and "Retry a failed send". It is merged in main, and the next commit
of main has the tag v2.0.

Tests, with a double of the gateway that fails on demand: test_sms_sent (it never fails),
test_sms_retry (it fails two times), test_sms_lost (it always fails), test_email_fallback (no phone number).
```

## What the agent made

- [design-note.pdf](../design-note.pdf), from [design-note.md](design-note.md).
- [notifier-classes.svg](notifier-classes.svg): a class diagram, from `example-class-sensors`.
- [data-model.svg](data-model.svg): a data model, from `example-er-measurements`.
- [deployment.svg](deployment.svg): a deployment diagram, from `example-deployment-sensor-network`.
- [sms-branch.svg](sms-branch.svg): a git graph, from `example-git-feature-branch`.
