# (C) Albert Mietus, 2026. Part of Castle/CCastle project

import logging; logger = logging.getLogger(__name__)
import pytest

import subprocess

@pytest.fixture
def python_runner():
    def _py_runner(script: str):
        _safety_checks(script)
        return _base__runner(cmd=["python", script])
    return _py_runner

@pytest.fixture
def CLI_runner():
    def _cli_runner(tool:str):
        _safety_checks(tool)
        return _base__runner(cmd=[tool])
    return _cli_runner


def validate_dummy(out, ignore_trainling_newline=True):
    EXPECT = "FOO"
    if ignore_trainling_newline:
        out = out.removesuffix('\n')
    assert EXPECT == out, f"Expecting: {EXPECT}, got {out=} -- {ignore_trainling_newline=}"





def _base__runner(cmd: list[str]):
    TIMEOUT     = 60 #seconds

    assert isinstance(cmd, list), "Plz specify a list of strings, -- not {cmd=}"
    for words in cmd:
        _safety_checks(words)

    try:
        logger.debug("subprocess.run:: cmd = %s", cmd)
        res = subprocess.run(cmd, shell=False, capture_output=True, text=True, timeout=TIMEOUT)
        logger.debug("-->%s", res)
    except subprocess.TimeoutExpired as err:
        assert False, f"TimeOut when running {cmd=}: {err}"
    except FileNotFoundError as err:
        assert False, f"Command not found {cmd=}: {err}"

    assert res.returncode == 0, f"Failed with {res.returncode}; stderr={res.stderr}; stdout={res.stdout}; res={res}"

    return res.stdout

def _safety_checks(tool):
    assert isinstance(tool, str),   f"Specify a string"
    assert len (tool.split()) == 1, f"Only one single world, not {tool}"
