from unittest import TestCase
from unittest.mock import Mock
from types import SimpleNamespace
from evidence import answer, MISSING, UNAVAILABLE


class Evidence(TestCase):
    def test_support(self):
        r, c = Mock(), Mock()
        r.invoke.return_value = [SimpleNamespace(metadata={"page": 2}, page_content="The green light means ready.")]
        c.invoke.return_value = '{"resposta":"Pronto","fonte":1,"trecho":"The green light means ready."}'
        self.assertIn("página 3", answer("Luz verde?", r, c))
        c.invoke.return_value = '{}'
        self.assertEqual(answer("Clima?", r, c), MISSING)
        c.invoke.return_value = '{"resposta":"abc","fonte":1,"trecho":"This quote is fabricated."}'
        self.assertEqual(answer("Outra?", r, c), MISSING)
        c.invoke.side_effect = RuntimeError("private")
        self.assertEqual(answer("Falha?", r, c), UNAVAILABLE)
