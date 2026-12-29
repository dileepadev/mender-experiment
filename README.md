# mender-experiment

A small invoicing library that exists to be broken. It is the first repository
[Mender](https://github.com/dileepadev/mender) ran on as a real GitHub App.

## What happened here

`main` always passes. Two branches each broke it in one way, and Mender took the
failed runs from there.

| What broke | What Mender did | How it ended |
| --- | --- | --- |
| A function was renamed and one caller was missed | [Opened a pull request](https://github.com/dileepadev/mender-experiment/pull/2) with the fix and a test that proves it | Merged by a person, and now part of `main` |
| A discount was applied after tax instead of before it | [Opened an issue](https://github.com/dileepadev/mender-experiment/issues/1) saying why it would not attempt a fix | Closed. The code runs, and only a person knows which answer is right |

Both failures were planted, so this shows that Mender works from end to end, not
how often it would help on a real project. For that, see Mender's
[benchmark](https://github.com/dileepadev/mender/blob/main/docs/benchmark.md).

## What is in it

| Path | What it is |
| --- | --- |
| `src/invoicing/` | Invoices, money, receipts, and payment reminders |
| `tests/` | The tests, including the one Mender wrote |
| `mender.yaml` | Opts the repository in to Mender, and limits what it may change |
| `CHANGELOG.md` | What each release contains |

## Run the checks

```bash
uv sync --dev
uv run ruff check .
uv run pytest
```

## Break it again

1. Create a branch, break something in `src/`, and push it.
2. Wait for CI to fail, and copy the URL of the failed run.
3. From a checkout of Mender, run `uv run mender run RUN_URL`. It writes its
   result to a file, and posts nothing here unless you add `--publish github`.

## License

[MIT](LICENSE)
