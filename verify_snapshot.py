"""Recompute Study 13 totals from the archived CSV. No network or third-party packages."""
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEARCH = ('OaiSearchBot', 'ClaudeSearchBot', 'PerplexityBot')
TRAINING = ('GptBot', 'ClaudeBot', 'GoogleExtended')


def summarize(rows):
    domains = set()
    cohorts = defaultdict(Counter)
    totals = Counter()
    for line, row in enumerate(rows, 2):
        def flag(key):
            value = row[key]
            if value not in ('true', 'false'):
                raise ValueError(f'line {line}: invalid {key}')
            return value == 'true'

        domain = row['domain'].strip().lower().rstrip('.')
        if not domain or domain in domains:
            raise ValueError(f'line {line}: missing or duplicate domain')
        domains.add(domain)
        when = datetime.fromisoformat(row['auditedAt'].replace('Z', '+00:00'))
        if when.date().isoformat() != '2026-12-26' or row['httpStatus'] != '200':
            raise ValueError(f'line {line}: date or response outside snapshot')

        search = any([flag('blocks' + bot) for bot in SEARCH])
        training = any([flag('blocks' + bot) for bot in TRAINING])
        mentions = [flag('mentions' + bot) for bot in SEARCH]
        if (search != flag('blocksAnySearchCitationBot') or
                training != flag('blocksAnyTrainingBot')):
            raise ValueError(f'line {line}: aggregate flags disagree')
        stats = dict(domains=1, search_blocks=search, training_blocks=training,
                     names_search_bot=any(mentions))
        cohorts[row['cohort']].update(stats)
        totals.update(stats)
        for bot, named in zip(SEARCH, mentions):
            totals['not_named_' + bot] += int(not named)
        totals['no_named_search_bot'] += int(not any(mentions))
        totals['training_block_without_search_block'] += int(training and not search)
        totals['recorded_smart_split'] += int(flag('smartSplitTrainingVsSearch'))
    return {'totals': dict(totals), 'cohorts': dict(cohorts)}


if __name__ == '__main__':
    metadata = json.loads((ROOT / 'datapackage.json').read_text(encoding='utf8'))
    with (ROOT / metadata['resources'][0]['path']).open(encoding='utf-8-sig', newline='') as f:
        result = summarize(csv.DictReader(f))
    print(json.dumps(result, indent=2, sort_keys=True))
    expected = json.loads((ROOT / 'expected-summary.json').read_text(encoding='utf8'))
    if result != expected:
        raise SystemExit('Snapshot differs from the published summary')
