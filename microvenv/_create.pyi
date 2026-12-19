from collections.abc import Iterable
from os import PathLike

DEFAULT_ENV_DIR: str

def create(
    env_dir: str | PathLike[str] = ..., *, scm_ignore_files=Iterable[str]
) -> None: ...
def main() -> None: ...
