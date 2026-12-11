import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('cards', Path(__file__).with_name('profile-cards.py'))
cards = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cards)

class StaticCards(unittest.TestCase):
    def test_inline_animation_without_semicolon_keeps_markup(self):
        data = b'<svg xmlns="http://www.w3.org/2000/svg"><style>@keyframes fade {from {opacity:0;} to {opacity:1;}}</style><g style="opacity:0;animation:fade 1s"><text>141</text></g></svg>'
        result = cards.instant_svg(data)
        cards.validate_svg(result, 'fixture')
        self.assertIn(b'opacity:1;', result)
        self.assertIn(b'<text>141</text>', result)
        self.assertNotIn(b'animation:', result)

    def test_final_percentage_and_idempotency(self):
        data = b'<svg xmlns="http://www.w3.org/2000/svg"><style>@keyframes rank {0% {stroke-dashoffset:250;} 100% {stroke-dashoffset:200;}} .rank {animation:rank 1s;}</style><text>C</text></svg>'
        result = cards.instant_svg(data)
        self.assertIn(b'stroke-dashoffset:200;', result)
        self.assertEqual(cards.instant_svg(result), result)

    def test_active_content_and_error_cards_rejected(self):
        for body in ['<script>bad()</script><text>Hi</text>', '<text>Rate limit</text>']:
            with self.assertRaises(ValueError):
                cards.validate_svg(('<svg xmlns="http://www.w3.org/2000/svg">'+body+'</svg>').encode(), 'unsafe')

if __name__ == '__main__':
    unittest.main()
