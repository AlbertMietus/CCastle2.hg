# (C) Albert Mietus, 2026. Part of Castle/CCastle project

import logging; logger = logging.getLogger(__name__)
import pytest

from .. import python_runner, CLI_runner, validate_dummy

from castle.devTools.CLIs import CC_dummy


def test_1_CCdummy_function():
    out = CC_dummy.CC_dummy()
    validate_dummy(out, ignore_trainling_newline=False)

def test_2_CCdummy_python(python_runner):
    py_file = CC_dummy.__file__
    out = python_runner(py_file)
    validate_dummy(out)

def test_3_CCdummy_CLI(CLI_runner):
    out = CLI_runner("CC-dummy")
    validate_dummy(out)




