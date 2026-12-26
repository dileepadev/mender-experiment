# mender-experiment

A small invoicing library that exists to be broken. It is the first repository
[Mender](https://github.com/dileepadev/mender) runs on as a real GitHub App.

`main` always passes. Each `demo/` branch breaks it in one way:

| Branch | What is wrong | What Mender should do |
| --- | --- | --- |
| `demo/rename` | A function was renamed and one caller was missed | Open a pull request with a proven fix |
| `demo/discount` | A discount is applied after tax instead of before it | Open an issue, because the code runs and only a person knows which answer is right |

## Run the checks

```bash
uv sync --dev
uv run ruff check .
uv run pytest
```
