"""Prepare and verify operator inputs using one pinned stock projector."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from types import ModuleType
from xml.parsers.expat import ExpatError
from zipfile import BadZipFile, ZipFile


PROJECTOR = 'evaluation/archival-inspection/frus-correspondence-01/project.py'
PUBLISHER = 'https://raw.githubusercontent.com/HistoryAtState/frus/'
COLLECTION = 'https://history.state.gov/historicaldocuments/'
EDITION = re.compile(r'frus[0-9]{4}(?:-[0-9]{2,4})?v[0-9]{1,3}(?:p[0-9]{1,3})?')
DOC_ID = re.compile(r'd[1-9][0-9]{0,4}')


class Refused(Exception):
    """A provenance gate withheld before querying the native reader."""


def digest(raw):
    return sha256(raw).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def projector_from_archive(archive, expected_sha256):
    if digest(archive.read_bytes()) != expected_sha256:
        raise Refused('archive_sha256_mismatch')
    with ZipFile(archive) as stored:
        source = stored.read(PROJECTOR)
    module = ModuleType('archived_packet_projector')
    exec(compile(source, str(archive) + ':' + PROJECTOR, 'exec'), module.__dict__)
    if not isinstance(module.PIN, str) or not re.fullmatch(r'[0-9a-f]{40}', module.PIN):
        raise Refused('invalid_projector_revision')
    return module, digest(source)


def by_id(rows):
    result = {}
    for row in rows:
        ident = row['id']
        if not isinstance(ident, str) or not DOC_ID.fullmatch(ident) or ident in result:
            raise Refused('invalid_source_membership')
        result[ident] = row
    if not result:
        raise Refused('invalid_source_membership')
    return result


def bindings(folder, raw, edition_url, volume_url, revision):
    manifest = read_json(folder / 'source-map.json')
    corpus = read_json(folder / 'corpus.json')
    if manifest['volume_sha256'] != digest(raw) or manifest['volume_bytes'] != len(raw):
        raise Refused('source_manifest_volume_mismatch')
    if manifest['volume_url'] != volume_url:
        raise Refused('source_manifest_url_mismatch')
    sources, records = by_id(manifest['sources']), by_id(corpus['sources'])
    if set(sources) != set(records):
        raise Refused('invalid_source_membership')
    for ident, row in records.items():
        source = sources[ident]
        if row['original_ref'] != revision:
            raise Refused('publisher_revision_mismatch')
        if row['original_path'] != edition_url + ident or row['original_path'] != source['url']:
            raise Refused('source_path_mismatch')
        begin, end = source['volume_byte_start'], source['volume_byte_end']
        name = 'sources/' + ident + '.xml'
        if (type(begin) is not int or type(end) is not int or not 0 <= begin < end <= len(raw)
                or source['file'] != name
                or digest(raw[begin:end]) != source['sha256']
                or (folder / name).read_bytes() != raw[begin:end]):
            raise Refused('original_slice_mismatch')
        projection = row['text']
        if (not isinstance(projection, str) or len(projection) != source['projection_characters']
                or digest(projection.encode()) != row['sha256']
                or row['sha256'] != source['projection_sha256']):
            raise Refused('canonical_projection_mismatch')
    return sources, records


def verify(args):
    projector, projector_digest = projector_from_archive(args.archive, args.archive_sha256)
    raw = args.volume.read_bytes()
    if digest(raw) != args.volume_sha256:
        raise Refused('volume_sha256_mismatch')
    if not EDITION.fullmatch(args.edition):
        raise Refused('invalid_edition')
    is_synthetic = args.volume_url.startswith('urn:synthetic:')
    if not is_synthetic and args.volume_url != PUBLISHER + projector.PIN + '/volumes/' + args.edition + '.xml':
        raise Refused('publisher_volume_url_mismatch')
    edition_url = COLLECTION + args.edition + '/'
    projector.URL, projector.RECORD = args.volume_url, edition_url
    revision = projector.PIN

    with TemporaryDirectory(prefix='verified-packet-', dir=args.operator.parent) as folder:
        stock = Path(folder) / 'stock'
        if args.command == 'prepare':
            identifiers = args.ids
            if len(set(identifiers)) != len(identifiers) or any(not DOC_ID.fullmatch(i) for i in identifiers):
                raise Refused('invalid_source_membership')
            if args.operator.exists():
                raise Refused('operator_path_exists')
        else:
            old_sources, old_records = bindings(args.operator, raw, edition_url, args.volume_url, revision)
            identifiers = old_records.keys()
        projector.IDS = set(identifiers)
        projector.project(raw, stock)
        new_sources, new_records = bindings(stock, raw, edition_url, args.volume_url, revision)
        if args.command == 'check':
            if old_sources != new_sources:
                raise Refused('original_slice_mismatch')
            if old_records != new_records:
                raise Refused('canonical_projection_mismatch')
        else:
            stock.rename(args.operator)

    return {'status': 'verified', 'native_reached': False, 'edition': args.edition,
            'source_kind': 'synthetic' if is_synthetic else 'publisher',
            'projector_compatibility_revision': revision,
            'source_volume_sha256': args.volume_sha256,
            'projector_sha256': projector_digest, 'archive_sha256': args.archive_sha256,
            'source_count': len(new_records), 'exact_stock_projection': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('prepare', 'check'))
    parser.add_argument('--archive', required=True, type=Path)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--volume', required=True, type=Path)
    parser.add_argument('--volume-sha256', required=True)
    parser.add_argument('--edition', required=True)
    parser.add_argument('--volume-url', required=True)
    parser.add_argument('--operator', required=True, type=Path)
    parser.add_argument('--ids', nargs='+', default=())
    args = parser.parse_args()
    if args.command == 'prepare' and not args.ids:
        parser.error('prepare requires at least one source ID')
    try:
        receipt = verify(args)
    except Refused as err:
        receipt = {'status': str(err), 'native_reached': False}
    except (AssertionError, KeyError, TypeError, ValueError, OSError, BadZipFile, ExpatError) as err:
        receipt = {'status': 'invalid_packet_or_archive', 'native_reached': False,
                   'error_type': type(err).__name__}
    print(json.dumps(receipt, indent=2))
    return 0 if receipt['status'] == 'verified' else 1


if __name__ == '__main__':
    sys.exit(main())
