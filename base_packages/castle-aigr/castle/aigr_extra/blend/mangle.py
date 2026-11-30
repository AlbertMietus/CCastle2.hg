# (C) Albert Mietus, 2024. Part of Castle/CCastle project

import typing as PTH                                       # Python TypeHints
import logging; logger = logging.getLogger(__name__)

from castle.aigr import ID, Part

NameTypes:   PTH.TypeAlias = ID|Part|str
OptNameType: PTH.TypeAlias = PTH.Optional[NameTypes]

def mangle_event_handler(*,
                         protocol: OptNameType=None,
                         event:    OptNameType=None,
                         port:     OptNameType=None) ->ID:

    """Flatten the 3 name-parts of an event-handler to a single ID-string"""
    DEFAULT_NAME='default'
    logger.debug("mangle_event_handle(protocol=%s, event=%s, port=%s)", protocol, event, port)

    protocol = NameTypes_2_str(protocol) if protocol else DEFAULT_NAME
    event    = NameTypes_2_str(event)    if event    else DEFAULT_NAME
    port     = NameTypes_2_str(port)     if port     else DEFAULT_NAME

    name = ID(f'{protocol}_{event}__{port}')
    logger.debug("\t=>%s", name)
    return name


def NameTypes_2_str(name: NameTypes)-> str:
    """Given the name of a protocol/port event, return the str value.
       It always remove 'self'
       """

    if isinstance(name, ID):
        txt = str(name)
    elif isinstance(name, Part):
        txt = f"{name.base}.{name.attribute}"   #XXX
    elif isinstance(name, str):
        txt=name
    else:
        if not isinstance(name, NameTypes):
            logger.error("name (%s) is not an expected type (%s);use str() (>>%s<<)) and hope for the best",
                            name, type(name), txt)
        else:
            logger.error("Internal error")
        txt = str(name)
    txt = txt.removeprefix("self.")
    txt = txt.replace('.','_')
    return txt
