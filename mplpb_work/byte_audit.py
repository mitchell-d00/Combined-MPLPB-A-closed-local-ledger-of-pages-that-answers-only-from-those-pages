"""Bounded local byte/cost audits, never claims of truth or universal optimality.

All description costs include the full decoder module bytes. A shared Python
interpreter is an explicit prerequisite, not a zero-cost universal machine.
Reference accounting compares actual lossless UTF-8 JSON bytes plus supplied
initialization/lookup/maintenance byte artifacts. It does not estimate tokens.
"""
from __future__ import annotations
import ast
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

MAX_BYTES = 16 * 1024 * 1024
MAX_BITS = 16384


class AuditError(ValueError):pass


def _bytes(value, limit=MAX_BYTES):
    if not isinstance(value, bytes) or len(value)>limit:raise AuditError('Expected bounded bytes')
    return value


def _integer(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        result = node.value
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        result = _integer(node.operand); result = -result if isinstance(node.op,ast.USub) else result
    elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add,ast.Sub,ast.Mult,ast.FloorDiv,ast.Pow)):
        left,right = _integer(node.left),_integer(node.right)
        if isinstance(node.op,ast.Pow):
            if right<0 or right>MAX_BITS or abs(left).bit_length()*right>MAX_BITS:raise AuditError('Power budget exceeded')
            result=left**right
        elif isinstance(node.op,ast.Mult):
            if left.bit_length()+right.bit_length()>MAX_BITS:raise AuditError('Product budget exceeded')
            result=left*right
        elif isinstance(node.op,ast.FloorDiv):
            if not right:raise AuditError('Zero divisor')
            result=left//right
        elif isinstance(node.op,ast.Add):result=left+right
        else:result=left-right
    else:raise AuditError('Only bounded integer arithmetic is allowed')
    if result.bit_length()>MAX_BITS:raise AuditError('Integer budget exceeded')
    return result


def integer_description(expression, decimal):
    if not isinstance(expression,str) or len(expression)>256:raise AuditError('Expression budget exceeded')
    if not isinstance(decimal,str) or len(decimal)>4096 or not decimal.lstrip('-').isdigit():raise AuditError('Expected bounded decimal literal')
    try:value=_integer(ast.parse(expression,mode='eval').body); expected=int(decimal)
    except (SyntaxError,RecursionError,ValueError) as exc:raise AuditError('Invalid bounded integer description') from exc
    decoder=Path(__file__).read_bytes()
    cost=len(expression.encode('utf-8'))+len(decoder)
    return dict(equal=value==expected,literal_bytes=len(decimal.encode('utf-8')),expression_bytes=len(expression.encode('utf-8')),
                decoder_bytes=len(decoder),decoder_sha256=hashlib.sha256(decoder).hexdigest(),
                description_bytes_including_decoder=cost,saves_bytes=cost<len(decimal.encode('utf-8')),
                interpreter=sys.version,interpreter_prerequisite='shared Python runtime, excluded from both encodings',
                universal_minimality_established=False,model_tokens=None)


def reference_cost(values, *, initialization=b'', lookup=b'', maintenance=b''):
    if not isinstance(values,list) or len(values)>10000 or any(not isinstance(v,str) for v in values):raise AuditError('Expected bounded string list')
    overhead=sum(len(_bytes(v)) for v in (initialization,lookup,maintenance))
    literal=json.dumps(values,ensure_ascii=False,separators=(',',':')).encode('utf-8');_bytes(literal)
    dictionary=[];indices={};references=[]
    for value in values:
        if value not in indices:indices[value]=len(dictionary);dictionary.append(value)
        references.append(indices[value])
    encoded=json.dumps(dict(dictionary=dictionary,references=references),ensure_ascii=False,separators=(',',':')).encode('utf-8');_bytes(encoded)
    packet=json.loads(encoded)
    restored=[packet['dictionary'][i] for i in packet['references']]
    decoder=Path(__file__).read_bytes()
    total=len(encoded)+len(decoder)+overhead
    return dict(roundtrip=restored,literal_bytes=len(literal),dictionary_and_references_bytes=len(encoded),
                decoder_bytes=len(decoder),decoder_sha256=hashlib.sha256(decoder).hexdigest(),other_declared_bytes=overhead,
                total_encoded_bytes=total,saves_bytes=total<len(literal),saved_bytes=len(literal)-total,
                model_tokens=None,human_lookup_seconds=None,global_optimality_established=False)


def compare_bytes(left,right, *, needle=None,max_bytes=MAX_BYTES):
    if type(max_bytes) is not int or not 0<=max_bytes<=MAX_BYTES:raise AuditError('Invalid byte budget')
    _bytes(left,max_bytes);_bytes(right,max_bytes)
    if needle is not None:_bytes(needle,max_bytes)
    return dict(scope='complete_supplied_bytes_only',left_bytes=len(left),right_bytes=len(right),
                left_sha256=hashlib.sha256(left).hexdigest(),right_sha256=hashlib.sha256(right).hexdigest(),
                identical=left==right,needle_in_left=None if needle is None else needle in left,
                needle_in_right=None if needle is None else needle in right,global_omission_established=False,
                edition_authenticity_established=False,world_truth_established=False)


def measured_call(operation):
    start=time.monotonic();cpu=time.process_time()
    value=operation()  # An exception stays an exception, never a successful metric receipt.
    return dict(value=value,wall_seconds=time.monotonic()-start,cpu_seconds=time.process_time()-cpu,
                peak_rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                peak_rss_units='bytes' if sys.platform=='darwin' else 'KiB',
                peak_rss_scope='process_lifetime_high_water_not_incremental',
                human_seconds=None,money=None,model_tokens=None)


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='operation',required=True)
    numeric=commands.add_parser('integer');numeric.add_argument('expression');numeric.add_argument('decimal')
    editions=commands.add_parser('compare');editions.add_argument('left',type=Path);editions.add_argument('right',type=Path)
    editions.add_argument('--needle')
    args=parser.parse_args()
    try:
        if args.operation=='integer':result=integer_description(args.expression,args.decimal)
        else:
            def read(path):
                with path.open('rb') as stream:return _bytes(stream.read(MAX_BYTES+1))
            result=compare_bytes(read(args.left),read(args.right),needle=None if args.needle is None else args.needle.encode('utf-8'))
    except (AuditError,OSError) as exc:parser.error(str(exc))
    print(json.dumps(result,sort_keys=True,ensure_ascii=False))


if __name__=='__main__':main()
