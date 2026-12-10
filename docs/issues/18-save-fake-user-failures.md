## What and why
Replaying an old chat does not work once the bot changes. So we save the scenario, not the transcript.

## Checklist
- [ ] Write a script that turns a failed fake-user run into a scenario: persona, goal, hidden fact, key user lines and a few allowed rephrasings
- [ ] Save it in data/cases/regression with origin=fake_user
- [ ] Keep the original transcript next to it for reference
- [ ] The validator blocks these from ever entering heldout

## Done when
one real failure is saved and replays as a scenario.

## Depends on
17
