# (C) Albert Mietus, 2025- Part of Castle/CCastle project
import logging; logger = logging.getLogger(__name__)
import pytest

from castle import aigr

from . import *

def test_1_aName_parsed_as_ID_becomes_str(castle_parser):
    txt="aName"
    name = castle_parser(txt, start='ID')
    logger.debug(f"{txt=} ==> {name=} -- {type(name)=}")

    assert isinstance(name, str)
    assert name == txt

def test_2a_shortName_parsed_as_nameID_becomes_ID(castle_parser):
    txt="shortName"
    name = castle_parser(txt, start='nameID')
    logger.debug(f"{txt=} ==> {name=}")
    verify_ID(name, txt)

def test_2b_shortName_parsed_as_namePath_becomes_ID(castle_parser):
    txt="shortName"
    name = castle_parser(txt, start='namePath')
    logger.debug(f"{txt=} ==> {name=}")
    verify_ID(name, txt)


def test_3a_dottedName_parsed_as_namePath_becomes_Part(castle_parser):
    txt="dotted.name"
    Part = castle_parser(txt, start='namePath')
    logger.debug(f"{txt=} ==> {Part=}")
    verify_ID_list(Part, txt)

def test_3b_dottedName_parsed_as_namePath_becomes_Part(castle_parser):
    txt="self.name"
    Part = castle_parser(txt, start='namePath')
    logger.debug(f"{txt=} ==> {Part=}")
    verify_ID_list(Part, txt)


def test_4_selfDotted_parsed_as_namePath_becomes_Part(castle_parser):
    txt=".name"
    Part = castle_parser(txt, start='namePath')
    logger.debug(f"{txt=} ==> {Part=} -- {type(Part)=}")
    verify_ID_list(Part, "self.name")



@pytest.mark.xfail(reason="aigr.Part() can handle only 2 parts. Design ID-Path oid first")
def test_99_LongdottedName_parsed_as_namePath_becomes_Part(castle_parser):
    txt="foo.qaz.bar"
    Part = castle_parser(txt, start='namePath')
    logger.debug(f"{txt=} ==> {Part=}")
    verify_ID_list(Part, txt)




def verify_ID(name, txt):
    assert isinstance(name, aigr.ID), f"Expecting an ID, got: {type(name)=} :: {name}"
    assert str(name) == txt

def verify_ID_list(part, dottedName):
    assert isinstance(part, aigr.Part),       f"Expecting a Part, got: {type(part)=} :: {part}"
    names = dottedName.split('.')
    assert len(names) == 2,               "Now, aigr.Part can handle on 2 parts, and we dont test longer dottedNames"
    verify_ID(part.base, names[0])
    verify_ID(part.attribute, names[1])
