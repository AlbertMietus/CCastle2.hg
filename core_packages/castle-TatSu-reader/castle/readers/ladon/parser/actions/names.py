# (C) Albert Mietus, 2025. Part of Castle/CCastle project
import logging; logger = logging.getLogger(__name__)

from castle import aigr

from .support_functions import flat_list
from ._debug import add_debug_logging

@add_debug_logging
class Names():
    def ID(self, ast):
        return aigr.ID(ast)
    def nameID(self, ast):
        return aigr.ID.Def(ast)
    def nameRef(self, ast):
        return aigr.ID.Ref(ast, context=None)
    def typeID(self, ast):
        return aigr.ID.Ref(name=ast, context='type')             # XXX HACK
    def auto_self(self, ast):
        return aigr.ID(name=ast, context='self')           # XXX HACK
    def namePath(self, ast):
        names = flat_list(ast)
        if len(names)==1:
            name=names[0]
            assert isinstance(name, aigr.ID), f"{name=} should be an ID"
            return name
        else:
            assert len(names) == 2, f"currently Path only supports 2 parts --- {ast=}, {names=}"
            for n in names:
                assert isinstance(n, aigr.ID), f"{n=} should be an ID  --- {ast=}, {names=}"
            return aigr.Part(base=names[0], attribute=names[1])
