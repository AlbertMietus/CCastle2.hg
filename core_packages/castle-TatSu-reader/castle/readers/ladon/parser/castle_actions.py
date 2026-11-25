# (C) Albert Mietus, 2025. Part of Castle/CCastle project
import logging; logger = logging.getLogger(__name__)

from .actions import *
from .actions._debug import add_debug_logging


#DOC
## Almost all (semantics) Actions are defines in helper-classes -- which are defined in ./actions/*.py
## Those classes are "listed" below as base-classes.
##
## This is more-or-less based on the "interface segregation principle".
## Instead of one big class with many unrelated methods, those method are distributed over many small classes
## Each of those classes are (roughly) aligned with the PEG-rule-sets; see ./grammar/*.tatsu

@add_debug_logging
class DefaultActions():
    def _default(self, ast):
        self.log_overlooked_rule(ast)
        return ast

    def log_overlooked_rule(self, ast):
        if ast is not None:
            if isinstance(ast, str):
                logger.warning("No action for '%s':%s", ast, type(ast).__name__)
            else:
                logger.warning("No action for: %s -- %r", type(ast).__name__, ast)
        return ast

    def _ToDo_(self, ast):
        logger.info("WARNING: Found an ToDo stub: %r", ast)
        return ast

class CastleActions(
        DefaultActions,
        Names,
        ParmsArgs,
        Protocols,
        Components,
        Meta,
        Literals,
        Files,
        Body,
        ):
    pass
