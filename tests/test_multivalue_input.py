from __future__ import unicode_literals

import unittest

from django.utils.datastructures import MultiValueDict

from django_select2.widgets import MultipleSelect2HiddenInput

try:
    from django.utils.datastructures import MergeDict
except ImportError:
    MergeDict = None


class MultipleSelect2HiddenInputTests(unittest.TestCase):
    def setUp(self):
        self.widget = MultipleSelect2HiddenInput()

    def test_repeated_values_preserve_order(self):
        data = MultiValueDict({"choices": ["second", "first", "second"]})
        self.assertEqual(
            self.widget.value_from_datadict(data, {}, "choices"),
            ["second", "first", "second"],
        )

    def test_missing_multivalue_key_returns_empty_list(self):
        self.assertEqual(
            self.widget.value_from_datadict(MultiValueDict(), {}, "choices"), []
        )

    def test_plain_dictionary_preserves_value(self):
        self.assertEqual(
            self.widget.value_from_datadict({"choices": "first"}, {}, "choices"),
            "first",
        )

    def test_missing_dictionary_key_returns_none(self):
        self.assertIsNone(self.widget.value_from_datadict({}, {}, "choices"))

    @unittest.skipIf(MergeDict is None, "Django no longer provides MergeDict")
    def test_legacy_merged_values_use_first_matching_dictionary(self):
        data = MergeDict(
            MultiValueDict({"choices": ["second", "first"]}),
            MultiValueDict({"choices": ["third"]}),
        )
        self.assertEqual(
            self.widget.value_from_datadict(data, {}, "choices"),
            ["second", "first"],
        )
