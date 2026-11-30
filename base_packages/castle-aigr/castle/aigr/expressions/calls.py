# (C) Albert Mietus, 2023-2024. Part of Castle/CCastle project

from __future__ import annotations # Postponed evaluation of annotations
import logging; logger = logging.getLogger(__name__)

import typing as PTH                                                                                 # Python TypeHints
from dataclasses import dataclass, KW_ONLY
from dataclasses import field as dc_field

from .. import AIGR, ID, errors, OptionalArgumentList
from . import _expression



class _call(_expression): pass

@dataclass
class Call(_call):
    """ A `Call` is e.g. a method/function-call; but also a call by a 'function-pointer' is a `Call` too"""
    _: KW_ONLY
    callable  : ID|AIGR # Often a ID(ref), "function-pointer" is an option too
    arguments : OptionalArgumentList = None   #Note: It's a tuple not as list()


@dataclass
class Part(_call):
    """A `Part` is like 'a.b' (attribute) or `a[1]` (index). It's illegal to use both 'attribute' and 'index' together.

       .. warning:: XXX ToDo ImproveIdeas

          * It was/is moduled as a _call (see below), but that is strange. It now feels more like an ID; or someting in names.py
            - OLD : It's a `_call` as the compiler will call a method (on 'base') to calculate the result

          * It was not really used, only in 1 TestDouble (theSieve). Not in HelloWorld; where ``ID(`self.HelloWorld')`` is used
          * Having both attribute xor index is strange, AND no option to extent (like for "->", or whatever
          * Way only 2 parts. How about `foo.qaz.bar`?
            - Will that become `Part(Part(foo, qaz), bar)`, or  `Part(foo, Part(qaz, bar))`.
            - Possible we need to module is as a path/list, like _expression(); especially `Compare`
          * Have a aux baseclass (part_base), with aux-subclases: AttrPart, IndexPart, ... SlicePart, ArrowPart -- extendable
            - Part can become ID-Path, with a base and a sequence of part_base'es

        That is all future work. Now I focus on elemental-HelloWorld::
        The Tatsu-parser and the RPY-writer can work with the currentt 2-level-Part"""

    base      : PTH.Optional[AIGR]          # Usually an ID, but can be a ref/pointer, return-value etc
    _: KW_ONLY
    attribute : PTH.Optional[AIGR] = None   # Usually an ID
    index     : PTH.Optional[AIGR] = None   # Can be a number, an ID, or ....

    def __post_init__(self):
        if (self.attribute is not None) and (self.index is not None):
            raise errors.PartError(f"Use only ONE:  attribute or index, not both:: {self.attribute} and {self.index}")   # pragma: no mutate
        if (self.attribute is None) and (self.index is  None):
            raise errors.PartError("Use ONE: attribute or index - now both are None")                                   # pragma: no mutate

