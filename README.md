# GitHub workflow sandbox

A small repository for practicing branches, pull requests, and automated tests.

## Run the tests

Use Python 3.12 from the repository root. The suite uses the Python standard library and needs no extra packages.

```sh
python -B -m unittest discover -v
```

The same suite runs in [GitHub Actions](../../actions) on pull requests and on pushes to `main`.
