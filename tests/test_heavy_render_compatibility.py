from unittest import TestCase

from django.http import QueryDict
from django_select2.widgets import HeavySelect2MultipleWidget


class HeavyWidgetTests(TestCase):
    def test_multiple_selection_retains_values_and_script_id(self):
        widget = HeavySelect2MultipleWidget(
            attrs={"id": "persistent-id"},
            data_url="/choices/",
            choices=[("a", "Alpha"), ("b", "Beta")],
        )
        html = str(widget.render("choices", ["a", "b"], attrs={"id": "render-id"}))
        self.assertIn('id="render-id"', html)
        self.assertIn("initMultipleHidden($('#render-id'))", html)
        self.assertIn('convertArrToStr(["a", "b"])', html)
        self.assertIn("multiple", html)
        self.assertEqual(widget.attrs, {"id": "persistent-id"})
        self.assertEqual(widget.value_from_datadict(QueryDict("choices=a&choices=b"), {}, "choices"), ["a", "b"])
