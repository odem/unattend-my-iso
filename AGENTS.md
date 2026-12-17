# AGENTS.md

Guidance for AI coding agents working in this repository.

## Project

`unattend_my_iso` (UMI Tools) — a Python CLI that turns stock distro ISOs into
fully unattended installs: it generates answer files (preseed/kickstart/cloud-init,
cloudbase for Windows), patches ISO contents (initramfs, squashfs), repacks them
with `xorriso`, and boots them under QEMU/KVM with managed networking
(bridges/NICs/firewall + dnsmasq).

Runtime Python: >= 3.8 (developed on 3.13). Setuptools `src/` layout, console
script `unattend_my_iso`.

## Commands

There is **no test suite**. The static check is pyright
(`pyrightconfig.json` — covers `src/**` and `scripts/**`, excludes
`templates/`, `data/`, `tests/`). Run it after code changes; there is no
lint/format config.

```bash
# One-time setup (apt deps + editable install into .venv)
make install-tools      # qemu-kvm xorriso ovmf swtpm wimtools isolinux mkisofs squashfs-tools
make install-pip        # pip install -r requirements.txt && python -m build

# Run (all targets follow this shape)
source .venv/bin/activate
python -m src.unattend_my_iso.main -tp build_all -tw . -tt <template> -to <overlay> -rv 2

# Or via make
make build              # -tp build_all (single TEMPLATE, default "mps")
make build-all          # -tp build_all -to "*" (all overlays)
make boot               # -tp vm_start
make stop               # -tp vm_stop
make restart            # stop then start
make install            # -tp vm_start -rbC true -rov true
make exec CMD=cmd1      # -tp exec -cc <CMD>
make target TARGET=x    # -tp <TARGET> — arbitrary processor target
make net-start          # -tp net_start (bridges/firewall flags)
make net-stop           # -tp net_stop
make clean              # rm -rf build dist src/*.egg-info + sudo rm -rf data/out/ (DESTRUCTIVE)
```

Key CLI flags (parsed in `src/unattend_my_iso/core/reader/reader_cli.py`):
`-tp` processor target, `-tw` template dir, `-tt` template name,
`-to` overlay glob, `-rv` verbosity 0–3, `-rD` daemonize,
`-rnpf`/`-rnpb`/`-rnpn` firewall/bridges/nics, `-cc` exec command.

**Gotcha:** calling `main()` with no arguments injects hard-coded debug
defaults (`const.py`: template `fedora`, `-tp addons`) and proceeds — it does
not print help or fail.

## Layout

```
src/unattend_my_iso/
  main.py               entry point: do_init() -> do_main()
  common/               const.py (all defaults), args.py, config.py, logging.py
  core/
    reader/             reader_cli.py (argparse surface), reader_config.py,
                        reader_toml.py           <- template parsing (desc.toml)
    processing/         processor.py orchestrates processor_base.py +
                        task_isogen / task_vmrun / task_networking
    generators/         answerfile, recipe (disk/partman), iso, iso_mod_initramfs,
                        iso_mod_squash, qemu, cloudbase
    vm/                 hypervisor_kvm.py, hypervisor_base.py
    net/                net_manager.py + bridges/nics/firewall variants
    files/              file_manager, mounts, contents, replacements
    subprocess/         caller.py
  addons/               pluggable steps built on addon_base.py:
                        answerfile, user, ssh, postinstall, grub, live,
                        cloudinit, cmd
templates/
  iso/<name>/desc.toml  per-distro templates: alma9, alma10, debian13, fedora,
                        fedora44srv, mps, mps-win11, omarchy4, ubuntu2604, xrdp
  addons/<layer>/       overlay dirs composited onto a base template
scripts/                dnsmasq.conf, dnsmasq_win.conf, create_ci_disk.bash,
                        create_vlandev.bash, run_dhcp_server.bash (sudo)
data/                   RUNTIME STATE: vm/, mounts/, out/, iso/ — never commit;
                        wiped by `make clean`
```

## Architecture flow

`main.py` → `CommandlineReader` (argparse → args object) →
`UmiTaskProcessor.do_process()` dispatches by `-tp` to a
`processor_task_*`. ISO generation tasks call `generators/` and step through
`addons/`; VM tasks drive `vm/hypervisor_kvm.py`; network tasks configure
bridges/firewall and dnsmasq. Templates are TOML (`templates/iso/*/desc.toml`)
merged with addon overlays (`templates/addons/*`); search paths are in
`common/const.py: GLOBAL_WORKPATHS` (`/etc/umi`, `/usr/share/umi`,
`~/.config/umi`, cwd).

## Conventions & gotchas

- **Version numbers live in four places and disagree** — `const.py
  APP_VERSION` (0.0.10, what the runtime reports), `pyproject.toml` (0.0.6),
  `setup.cfg` (0.0.1), `changelog.md` (0.0.8/0.0.9), `Makefile`
  (`PROJECT_VERSION`, 0.0.1). Bump `const.py` + `pyproject.toml` +
  `changelog.md` together on release; don't trust any single one.
- `requirements.txt` (requests, typing_extensions, pyyaml) and
  `pyproject.toml` duplicate dependency info.
- Template defaults (timezone `EU/Berlin`, keyboard `de`, subnet
  `10.10.123`, usernames/passwords) are in `common/const.py` — do not
  hard-code them elsewhere.
- Anything touching `data/` or `scripts/*.bash` (mounts, dnsmasq, disk loop
  devices) runs as root and mutates system state; never run these to "verify"
  a change.
- `README.md` is a stub; this file + `changelog.md` are the working docs.