# Flet Auto Update with DistroMate

Add auto update to Flet desktop apps without hand-rolling an updater around packed artifacts. This adapter keeps the normal `python -m flet pack` workflow and lets DistroMate own installers, release delivery, and update metadata.

Use this repo when you want `flet auto update`, `flet updater`, or `python flet auto update` support from one release flow.

## Why use it

- keep the normal `python -m flet pack` workflow
- ship installers and auto update releases through DistroMate
- start from the runnable app in `example/`

## Requirements

- Python 3.10+
- Flet CLI
- DistroMate CLI available on `PATH`

## Install

```bash
pip install distromate-cli distromate-flet
```

Official site: `https://www.distromate.net/`

## Example

The minimal runnable app lives in `example/`.

```bash
cd example
python -m pip install -r requirements.txt
distromate package -v 0.1.0
```

To publish the same example:

```bash
distromate publish -v 0.1.0
```

## Usage

Point `distromate.yaml` at the builder plugin:

```yaml
source:
  type: adapter
  plugin: flet
  options:
    projectDir: .
    fletArgs:
      - --name
      - demo-app
      - app.py
```

Then run:

```bash
distromate package -v 1.2.3
distromate publish -v 1.2.3
```

## What this adapter does

- runs `python -m flet pack ...`
- derives metadata, icon, version, and executable paths from Flet args
- merges framework metadata with DistroMate package defaults
- hands the final app layout to DistroMate for installer and auto update release generation

## Open Source Boundary

- this adapter repo is open source
- DistroMate CLI is distributed separately
- the hosted release flow remains separate from this repo
- official website: `https://www.distromate.net/`

## Package

- package name: `distromate-flet`
- plugin command: `dm-plugin-flet`
- runnable app: `example/`

## License

MIT
