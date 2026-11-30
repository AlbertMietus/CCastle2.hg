# (C) Albert Mietus, 2026- Part of Castle/CCastle project
import logging; logger = logging.getLogger(__name__)
import pytest

from castle import aigr
from castle.aigr import ID, Part

from . import *

def test_1_empty_EH(castle_parser):
    txt = """std.invoke() on self.std {}"""
    handler = castle_parser(txt, start='event_handler')
    logger.debug(f"{txt=} ==> {handler=}")

    assert isinstance(handler, aigr.EventHandler)

    assert handler.name == 'std_invoke__std'

    assert isinstance(handler.protocol, ID) and handler.protocol == 'std'
    assert isinstance(handler.event, ID)    and handler.event    == 'invoke'

    port = handler.port
    assert isinstance(port, (ID, Part))
    if isinstance(port, Part):
        assert isinstance(port.base, ID) and port.base == 'self'
        assert isinstance(port.attribute, ID) and port.attribute == 'std'
    else:
        assert False, f"Not supported now: {port=}" 


    assert isinstance(handler.body, aigr.Body),  f"{handler.body=}"
    assert len(handler.body.statements) == 0, f"{handler.body.statements=}"
    from pprint import pformat
    logger.info(pformat(handler))



@pytest.mark.xfail(reason="The AIGR can't handle docstrings yet")
def test_4_DocComponent(castle_parser):
    txt="""\
std.invoke() on self.std
'''Doc the event-handler'''
{}"""
    got = castle_parser(txt, start='event_handler')
    assert isinstance(got, aigr.EventHandler)
    assert False, "XXX: docstring"



