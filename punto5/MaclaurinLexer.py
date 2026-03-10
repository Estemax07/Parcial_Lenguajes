# Generated from Maclaurin.g4 by ANTLR 4.13.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


def serializedATN():
    return [
        4,0,2,28,6,-1,2,0,7,0,2,1,7,1,1,0,3,0,7,8,0,1,0,4,0,10,8,0,11,0,
        12,0,11,1,0,1,0,4,0,16,8,0,11,0,12,0,17,3,0,20,8,0,1,1,4,1,23,8,
        1,11,1,12,1,24,1,1,1,1,0,0,2,1,1,3,2,1,0,2,1,0,48,57,3,0,9,10,13,
        13,32,32,32,0,1,1,0,0,0,0,3,1,0,0,0,1,6,1,0,0,0,3,22,1,0,0,0,5,7,
        5,45,0,0,6,5,1,0,0,0,6,7,1,0,0,0,7,9,1,0,0,0,8,10,7,0,0,0,9,8,1,
        0,0,0,10,11,1,0,0,0,11,9,1,0,0,0,11,12,1,0,0,0,12,19,1,0,0,0,13,
        15,5,46,0,0,14,16,7,0,0,0,15,14,1,0,0,0,16,17,1,0,0,0,17,15,1,0,
        0,0,17,18,1,0,0,0,18,20,1,0,0,0,19,13,1,0,0,0,19,20,1,0,0,0,20,2,
        1,0,0,0,21,23,7,1,0,0,22,21,1,0,0,0,23,24,1,0,0,0,24,22,1,0,0,0,
        24,25,1,0,0,0,25,26,1,0,0,0,26,27,6,1,0,0,27,4,1,0,0,0,6,0,6,11,
        17,19,24,1,6,0,0
    ]

class MaclaurinLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    NUMBER = 1
    WS = 2

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
 ]

    symbolicNames = [ "<INVALID>",
            "NUMBER", "WS" ]

    ruleNames = [ "NUMBER", "WS" ]

    grammarFileName = "Maclaurin.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


