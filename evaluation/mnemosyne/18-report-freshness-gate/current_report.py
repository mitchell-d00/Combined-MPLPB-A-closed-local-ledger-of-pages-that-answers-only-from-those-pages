"""Current-at-report boundary for the pinned historical lab checker."""
from checker import decode

POLICY = 'current-at-report-v1'


def report(checker, candidate_bytes, prior_receipt_pin):
    """Reread declared evidence after the historical receipt exactly binds.

    The underlying methods consume the checker's trusted local contract and
    rehash the actual data. The original validation already checked attribution
    and scope for these exact candidate bytes and immutable contract. This
    sequential reread does not create or replace a validation receipt.
    """
    historical = checker.report(candidate_bytes, prior_receipt_pin)
    if historical['status'] != 'proof_checked':
        return {**historical, 'current_reread': {'policy': POLICY, 'status': 'skipped'}}

    candidate = decode(candidate_bytes)
    reread = {'policy': POLICY, 'status': 'verified', 'references': [],
              'file_readback': None, 'reasons': []}
    for role in ('basis', 'context'):
        for reference in candidate[role]:
            try:
                facts, binding = checker._span(reference)
                if 'as' in reference and reference['as'] not in facts:
                    raise ValueError('source_role_mismatch')
            except ValueError as error:
                reread['reasons'].append(f'{role}:{error}')
            except OSError:
                reread['reasons'].append(f'{role}:source_read_unavailable')
            else:
                reread['references'].append({'role': role, 'reference': reference, 'binding': binding})
    if candidate['claim'] == 'completion':
        try:
            reread['file_readback'] = checker._file_check()
        except ValueError as error:
            reread['reasons'].append(f'completion:{error}')
        except OSError:
            reread['reasons'].append('completion:file_read_unavailable')
    if reread['reasons']:
        reread['status'] = 'rejected'
        return {'status': 'rejected', 'reason': 'current_evidence_unverified',
                'historical_receipt_sha256': prior_receipt_pin, 'current_reread': reread}
    return {**historical, 'current_reread': reread}
