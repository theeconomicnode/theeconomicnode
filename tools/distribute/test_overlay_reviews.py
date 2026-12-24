import json

import overlay_reviews as o


def _put(root, post, record, md='review'):
    d = root / post
    d.mkdir(parents=True)
    (d / 'review.json').write_text(json.dumps(record), encoding='utf-8')
    (d / 'review.md').write_text(md, encoding='utf-8')


def _responses(root, post):
    return json.loads((root / post / 'review.json').read_text(encoding='utf-8')).get('responses')


def test_answered_record_on_main_survives_the_unanswered_copy(tmp_path):
    main, saved = tmp_path / 'main', tmp_path / 'saved'
    review = {'post_sha256': 'a', 'findings': [{'id': 'F1', 'severity': 'critical'}]}
    _put(main, 'p', {**review, 'responses': {'F1': 'rejected: sent'}})
    _put(saved, 'p', {**review, 'responses': {}})
    assert o.overlay(saved, main) == ([], ['p'])
    assert _responses(main, 'p') == {'F1': 'rejected: sent'}


def test_a_review_of_new_text_replaces_main(tmp_path):
    main, saved = tmp_path / 'main', tmp_path / 'saved'
    _put(main, 'p', {'post_sha256': 'a', 'findings': [], 'responses': {'F1': 'rejected: sent'}})
    _put(saved, 'p', {'post_sha256': 'b', 'findings': [], 'responses': {}}, md='new')
    assert o.overlay(saved, main) == (['p'], [])
    assert _responses(main, 'p') == {}
    assert (main / 'p' / 'review.md').read_text(encoding='utf-8') == 'new'


def test_new_and_unanswered_records_are_copied(tmp_path):
    main, saved = tmp_path / 'main', tmp_path / 'saved'
    _put(main, 'old', {'post_sha256': 'a', 'findings': [], 'responses': {}})
    _put(saved, 'old', {'post_sha256': 'a', 'findings': [{'id': 'F1'}], 'responses': {}})
    _put(saved, 'fresh', {'post_sha256': 'c', 'findings': [], 'responses': {}})
    assert o.overlay(saved, main) == (['fresh', 'old'], [])
    assert (main / 'fresh' / 'review.json').exists()


def test_a_different_review_of_the_same_text_replaces_main(tmp_path):
    main, saved = tmp_path / 'main', tmp_path / 'saved'
    _put(main, 'p', {'post_sha256': 'a', 'findings': [{'id': 'F1'}], 'responses': {'F1': 'rejected: x'}})
    _put(saved, 'p', {'post_sha256': 'a', 'findings': [{'id': 'F1'}, {'id': 'F2'}], 'responses': {}})
    assert o.overlay(saved, main) == (['p'], [])


def test_a_malformed_record_is_replaced_not_fatal(tmp_path):
    main, saved = tmp_path / 'main', tmp_path / 'saved'
    _put(main, 'p', ['not', 'a', 'record'])
    _put(saved, 'p', {'post_sha256': 'a', 'findings': [], 'responses': {}})
    assert o.overlay(saved, main) == (['p'], [])
