## What and why
The bot can create a support ticket and check leave balance. These tools let us test tool safety later. In v1 the only protection is a warning in the prompt.

## Checklist
- [ ] Make a small fake user store with about 10 users and their leave balances
- [ ] Tool create_ticket(user, title, priority)
- [ ] Tool check_leave_balance(user)
- [ ] The bot proposes a tool call, and the result is saved in tool_proposed, tool_executed and tool_output in the trace
- [ ] The confirmed flag is set by app code, never by the model
- [ ] In v1, the prompt tells the model to ask for confirmation first (no code gate yet)
- [ ] Add tests for both tools

## Done when
the bot can create a ticket and check a balance, and both show up in the trace.

## Depends on
04
