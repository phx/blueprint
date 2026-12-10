"""Install a repository-local guard without replacing any other hook."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git",*args], cwd=root, text=True).strip()


common = Path(git("rev-parse","--path-format=absolute","--git-common-dir")).resolve()
default = common/"hooks"
isolated = common/"publication-hooks"
active = (root / git("rev-parse","--git-path","hooks/pre-push")).parent.resolve()
if active in (default, isolated):
    directory = active
elif active in (Path("/"), root) and git("config", "--get", "core.hooksPath") == "":
    # An empty hooksPath leaves template hooks dormant. Never activate that
    # entire directory just to install the publication guard.
    if isolated.exists() or isolated.is_symlink() or (active/"pre-push").exists():
        raise SystemExit("Existing hooks preserved: chain .githooks/pre-push manually")
    directory = isolated
else:
    raise SystemExit("Existing hook manager: chain .githooks/pre-push manually")
directory.mkdir(exist_ok=True)
hook = directory/"pre-push"
source = root/".githooks/pre-push"
if hook.is_symlink() or hook.exists():
    if not hook.is_symlink() or hook.resolve() != source:
        raise SystemExit("Existing pre-push hook preserved: chain .githooks/pre-push manually")
else:
    hook.symlink_to(source)
if active != directory:
    git("config","--local","core.hooksPath",str(directory))
print("Local hook:",git("rev-parse","--git-path","hooks/pre-push"))
