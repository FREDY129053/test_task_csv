import os
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


@pytest.fixture(scope="session")
def tmp_path(pytestconfig):
    return Path(pytestconfig._global_tmp_dir)


def pytest_configure(config):
    global_tmp_dir = tempfile.mkdtemp(prefix="pytest_global_")
    config._global_tmp_dir = global_tmp_dir


def pytest_unconfigure(config):
    tmp_dir = config._global_tmp_dir
    if tmp_dir and os.path.isdir(tmp_dir):
        try:
            import shutil

            shutil.rmtree(tmp_dir)
        finally:
            config._global_tmp_dir = None
