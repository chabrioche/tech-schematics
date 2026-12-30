# Reminders by SMS for late loans

*Software design note · Library loan service · A fictional project*

## Context

The loan service of the library sends an email to a member when a loan is late. Many members do not read
it. This note adds a reminder by SMS, without a change to the code that decides who gets a reminder.

## Classes

![The interface Notifier, its two classes, and the class LoanService that uses it](notifier-classes.svg)

**Figure 1.** The classes of the notifications. `LoanService` knows the interface `Notifier` only. The new class
`SmsNotifier` implements it, as `EmailNotifier` does.

- `LoanService.remindLate()` finds the late loans and calls `send` for each member.
- `SmsNotifier` tries a failed send again, at most `retries` times.
- A setting chooses the notifier. Nothing else changes in `LoanService`.

## Data model

![The tables member, loan and book](data-model.svg)

**Figure 2.** The tables of the loans. PK is a primary key and FK is a foreign key. A loan refers to one member
and to one book.

The column `phone` of `member` is new. A member without a phone number gets an email, as before.

## Deployment

![A desk computer, an application server and a database server](deployment.svg)

**Figure 3.** The machines. The reminder job runs on the application server, once a day, and calls
`LoanService.remindLate()`. No new machine is needed.

## Branch and release

![The branch feature/sms starts from main and is merged before the tag v2.0](sms-branch.svg)

**Figure 4.** The work is on the branch `feature/sms`. It is merged in `main` after a review, and the release
is the tag `v2.0`.

## Tests

| Test | Checks |
| --- | --- |
| `test_sms_sent` | A late loan of a member with a phone number sends one SMS |
| `test_sms_retry` | A failed send is tried again, at most `retries` times |
| `test_email_fallback` | A member without a phone number gets an email |
