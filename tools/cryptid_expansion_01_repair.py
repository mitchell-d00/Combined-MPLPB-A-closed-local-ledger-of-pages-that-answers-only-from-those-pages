"""Fixture-only correction for case-varying literals; original run remains frozen."""
from pathlib import Path
import copy,re
from tools.cryptid_expansion_01 import NAMES
LOOKUP={k.casefold():v for k,v in NAMES.items()}
PATTERN=re.compile('|'.join(re.escape(k) for k in sorted(NAMES,key=len,reverse=True)),re.I)
def literal(match):
 before=match[0];after=LOOKUP[before.casefold()]
 # Preserve sentence-initial article capitalization, not the old entity spelling.
 if before.startswith('The ') and after.startswith('the '):after=after[0].upper()+after[1:]
 if before.isupper():after=after.upper()
 return after

def correct(value):
 if isinstance(value,str):return PATTERN.sub(literal,value)
 if isinstance(value,list):return [correct(v) for v in value]
 if isinstance(value,dict):return {k:correct(v) for k,v in value.items()}
 return copy.deepcopy(value)
