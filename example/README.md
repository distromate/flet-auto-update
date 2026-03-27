# Flet Example

Minimal Flet desktop app for `distromate-flet`. This example lives under `plugins/flet/example` so it can be synced into a standalone public repo as-is.

Make sure `distromate` and `dm-plugin-flet` are available on `PATH` before packaging.

## Install

```bash
python -m pip install -r requirements.txt
```

## Package

```bash
distromate package -v 0.1.0
```

## Test

```bash
python test.py
```

## Publish

Run `distromate publish` directly; if `publish.appId` is missing, DistroMate creates one on first publish:

```bash
distromate publish -v 0.1.0
```
