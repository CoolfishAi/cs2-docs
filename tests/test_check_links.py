from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from scripts import check_links


@pytest.mark.parametrize("code, expected", [(200, "redirect"), (403, "blocked"),
                                            (404, "dead"), (502, "error")])
def test_redirect_preserves_terminal_http_error(code, expected):
    # ESEA redirects to another host that may reject the automated request.
    response = MagicMock(status_code=code, url="https://play.esea.net/",
                         history=[SimpleNamespace(status_code=301)])
    response.__enter__.return_value = response
    with patch.object(check_links.requests, "get", return_value=response):
        status, detail = check_links.check("https://esea.net")
    assert status == expected
    assert detail == f"301 → https://play.esea.net/ ({code})"
