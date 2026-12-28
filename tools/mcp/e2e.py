"""End-to-end check of the research MCP server with the official MCP Python SDK (pip install "mcp>=2.3").

Connects the way AI tools do, in both protocol eras (2026-07-28 discover, and the older initialize handshake), lists the
tools and calls every one of them. Exit code 0 only if all checks pass.

    python3 tools/mcp/e2e.py https://ten-research-mcp.theeconomicnode.workers.dev/mcp
"""
import asyncio
import json
import sys

from mcp import Client

EXPECTED = ['search_research', 'get_study', 'list_findings', 'list_questions', 'get_measure', 'get_dataset', 'read_data', 'get_citation',
            'search_research_index']
SITE = 'https://theeconomicnode.com/'


def data(result):
    assert not result.is_error, result.content[0].text if result.content else 'tool error'
    return result.structured_content or json.loads(result.content[0].text)


async def run(url, mode):
    async with Client(url, mode=mode) as client:
        tools = await client.list_tools()
        names = [t.name for t in tools.tools]
        assert names == EXPECTED, names
        assert all(t.annotations and getattr(t.annotations, "read_only_hint", None) for t in tools.tools)

        listed = data(await client.call_tool('search_research', {'kind': 'study', 'limit': 20}))
        assert listed['total'] >= 1, listed
        first = listed['results'][-1]  # the oldest study
        assert first['finding'] and first['doesNotShow'] and first['url'].startswith(SITE)
        hits = data(await client.call_tool('search_research', {'query': 'fees'}))
        assert hits['results'], hits

        study = data(await client.call_tool('get_study', {'study': first['url']}))
        assert study['findings'] and study['limitations'] and study['citation']['text']
        assert 'studyNumber' not in json.dumps(study)

        findings = data(await client.call_tool('list_findings', {'evidence': 'confirmatory'}))
        assert findings['findings'] and all(f['evidence'] == 'confirmatory' for f in findings['findings'])

        measures = data(await client.call_tool('get_measure', {}))
        assert measures['total'] >= 1
        one = data(await client.call_tool('get_measure', {'measure': measures['measures'][0]['id']}))
        assert one['current']['definition'] and one['usedBy']

        ds = data(await client.call_tool('get_dataset', {'study': first['url']}))
        assert 'CC0' in ds['license'] and ds['files'][0]['columns']

        rows = data(await client.call_tool('read_data', {'study': first['url'], 'limit': 5}))
        assert len(rows['rows']) == 5 and rows['next_cursor']
        more = data(await client.call_tool('read_data', {'study': first['url'], 'limit': 5, 'cursor': rows['next_cursor']}))
        assert more['rows'] and more['rows'][0] != rows['rows'][0]

        cite = data(await client.call_tool('get_citation', {'study': first['url'], 'format': 'bibtex'}))
        assert '@' in cite['record']

        idx = data(await client.call_tool('search_research_index', {'query': 'fee'}))
        assert idx['works'] and idx['works'][0]['note']

        missing = await client.call_tool('get_study', {'study': 'zzzz-no-such-study-qqqq'})
        assert missing.is_error
        print(f'{mode}: ok ({len(names)} tools, {listed["total"]} studies, {measures["total"]} measures)')


async def main(url):
    for mode in ('auto', 'legacy'):  # auto = 2026-07-28 discover; legacy = initialize handshake
        await run(url, mode)


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8787/mcp'))
