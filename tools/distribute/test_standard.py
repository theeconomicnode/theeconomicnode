"""The posting standard of December 18, 2026 (PLAYBOOK 7f): every thread part stands alone; 3 parts and 2 numbers per
part are defaults (warnings)."""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402


class FakePost:
    def __init__(self, parts, when=dt.datetime(2026, 12, 20, 14, 50, tzinfo=dt.timezone.utc), kind='study'):
        self._parts, self.scheduled, self.kind, self.platforms = parts, when, kind, ['bluesky']

    def parts(self, platform):
        return [{'text': t} for t in self._parts]


class StandardTests(unittest.TestCase):
    def test_part_pointing_back_fails(self):
        E, _ = check.check_parts_standalone(FakePost(['Small bitcoin coins move more.', "We'd need evidence from off the chain."]))
        self.assertEqual(len(E), 1)
        self.assertIn('part 2', E[0])

    def test_standalone_parts_pass(self):
        E, W = check.check_parts_standalone(FakePost(['Small bitcoin coins move more than they used to.',
                                                      'Moves between one owner\'s own wallets count as spending.']))
        self.assertEqual((E, W), ([], []))

    def test_demonstrative_with_subject_only_warns(self):
        E, W = check.check_parts_standalone(FakePost(['This study counted coins of 1,000 sats or more.']))
        self.assertEqual(E, [])
        self.assertTrue(any('opens with "This"' in w for w in W))
        E, _ = check.check_parts_standalone(FakePost(['That estimate ranges widely.']))
        self.assertEqual(len(E), 1)

    def test_older_posts_not_checked(self):
        old = FakePost(['That estimate ranges widely.'], when=dt.datetime(2026, 12, 18, tzinfo=dt.timezone.utc))
        self.assertEqual(check.check_parts_standalone(old), ([], []))

    def test_numbers_and_parts_warn(self):
        _, W = check.check_parts_standalone(FakePost(['Fees were 36% higher, 79% at the cheap end and 16% at the dear end.',
                                                      'A.', 'B.', 'C.']))
        self.assertTrue(any('3 numbers' in w for w in W))
        self.assertTrue(any('4 parts' in w for w in W))

    def test_years_scope_and_lists_not_counted(self):
        _, W = check.check_parts_standalone(FakePost(['In 2016–2024, amounts under $100 of 1,000 sats or more:\n'
                                                      '• cheapest: 79%\n• dearest: 16%\n• middle: 36%']))
        self.assertEqual(W, [])


class Dec19Audit(unittest.TestCase):
    def test_openers_that_name_their_subject_pass(self):
        for t in ('So far in 2026, big bitcoin coins moved 18 times their holdings.',
                  'Which currencies do Bitcoin amounts round to? Mostly the dollar, in 2020-2026.',
                  'Then-record fees in 2017 weighed most on small Bitcoin transactions.'):
            self.assertFalse(check.BACK_OPENER.match(t), t)
        for t in ('So fees rose.', 'Which is why fees rose.', 'Then fees rose.'):
            self.assertTrue(check.BACK_OPENER.match(t), t)

    def test_list_lines_count_as_sentences(self):
        listed = 'Big bitcoin coins slowed after 2022:\n• 44 times in 2014–19\n• 74 in 2020–22\n• 17 in 2023–25'
        self.assertLess(check.reading_grade(listed), check.GRADE_GUIDE + check.GRADE_WARN_MARGIN)


if __name__ == '__main__':
    unittest.main()


class SocialVoiceTests(unittest.TestCase):
    """Social voice audit, Dec 20, 2026 (PLAYBOOK 7f rules 2, 4, 5): warnings only, posts scheduled from Dec 22."""
    WHEN = dt.datetime(2026, 12, 23, 21, 0, tzinfo=dt.timezone.utc)

    def post(self, parts, slot='update', when=None):
        p = FakePost(parts, when=when or self.WHEN)
        p.labels = {'slot': slot}
        return p

    def test_comparison_first_single_post_is_clean(self):
        W = check.warn_social_voice(self.post(['With cash, small notes get spent and big ones get saved. Bitcoin did not work '
                                               'that way. From 2014 to 2025 the biggest pieces of bitcoin were often the busiest. '
                                               'A piece is not a person, though: one owner can hold many.',
                                               'The full study, with its data, methods and limitations: https://theeconomicnode.com/research/x/']))
        self.assertEqual(W, [])

    def test_number_first_warns(self):
        W = check.warn_social_voice(self.post(['36% higher. That was the going fee rate when room was short.']))
        self.assertTrue(any('first sentence carries a number' in w for w in W))

    def test_year_in_first_sentence_is_not_a_number(self):
        self.assertEqual(check.warn_social_voice(self.post(['From 2014 to 2025 the biggest pieces of bitcoin were often the busiest.'])), [])

    def test_if_you_and_trip_phrase_warn(self):
        W = check.warn_social_voice(self.post(['If you send bitcoin on a busy day, expect to pay more than luck would give.']))
        self.assertTrue(any('opens with "If you"' in w for w in W))
        self.assertTrue(any('than luck would give' in w for w in W))

    def test_thread_warns_outside_a_launch_only(self):
        parts = ['With cash, small notes get spent. Bitcoin did not work that way.',
                 'A big bitcoin coin is not a big holder, and moves between one owner\'s own wallets count too.']
        self.assertTrue(any('thread outside a launch' in w for w in check.warn_social_voice(self.post(parts))))
        self.assertEqual(check.warn_social_voice(self.post(parts, slot='launch')), [])

    def test_older_posts_are_left_alone(self):
        self.assertEqual(check.warn_social_voice(self.post(['36% higher.'], when=dt.datetime(2026, 12, 20, tzinfo=dt.timezone.utc))), [])
