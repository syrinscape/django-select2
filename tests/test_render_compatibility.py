from unittest import TestCase

from django_select2.widgets import Select2Widget


class SelectRenderingTests(TestCase):
    def test_optional_select_retains_blank_and_selection(self):
        widget = Select2Widget(choices=[("a", "Alpha")])
        original = list(widget.choices)
        html = str(widget.render("choice", "a", attrs={"id": "choice-id"}))
        self.assertIn('value=""', html)
        self.assertIn('value="a" selected', html)
        self.assertEqual(list(widget.choices), original)

    def test_required_select_does_not_add_blank(self):
        widget = Select2Widget(choices=[("a", "Alpha")])
        widget.is_required = True
        html = str(widget.render("choice", "a", attrs={"id": "choice-id"}))
        self.assertNotIn('value=""', html)


    def test_persistent_id_attaches_select_javascript(self):
        widget = Select2Widget(attrs={"id": "persistent-id"}, choices=[("a", "Alpha")])
        html = str(widget.render("choice", "a", attrs={}))
        self.assertIn('var hashedSelector = "#" + "persistent-id";', html)
