# hooks

**The check wired into the commit**

It blocks the mistakes that cannot be undone first. That is why the secret scan runs at the front.

| File | What it is |
|---|---|
| `__init__.py` | Package marker |
| `pre_commit.py` | The check that runs by itself before a push. Called from .git/hooks/pre-commit. |
