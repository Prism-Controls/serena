"""
Basic integration tests for the Visual Basic language server functionality.

These tests validate the functionality of the language server APIs
like request_document_symbols using the VB test repository.
"""

import pytest

from solidlsp import SolidLanguageServer
from solidlsp.ls_config import Language


@pytest.mark.vb
class TestVBLanguageServerBasics:
    """Test basic functionality of the VB language server."""

    @pytest.mark.parametrize("language_server", [Language.VB], indirect=True)
    def test_vb_language_server_initialization(self, language_server: SolidLanguageServer) -> None:
        """Test that VB language server can be initialized successfully."""
        assert language_server is not None
        assert language_server.language == Language.VB

    @pytest.mark.parametrize("language_server", [Language.VB], indirect=True)
    def test_vb_request_document_symbols_main(self, language_server: SolidLanguageServer) -> None:
        """Test request_document_symbols for main.bas."""
        all_symbols, _root_symbols = language_server.request_document_symbols("main.bas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        # Should detect subs and functions
        assert "ProcessUser" in symbol_names, "Should find ProcessUser sub"
        assert "FormatUserInfo" in symbol_names, "Should find FormatUserInfo function"
        assert "GetUserCount" in symbol_names, "Should find GetUserCount function"
        assert "Main" in symbol_names, "Should find Main sub"

    @pytest.mark.parametrize("language_server", [Language.VB], indirect=True)
    def test_vb_request_document_symbols_helper(self, language_server: SolidLanguageServer) -> None:
        """Test request_document_symbols for helper.bas."""
        all_symbols, _root_symbols = language_server.request_document_symbols("helper.bas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        assert "CalculateSum" in symbol_names, "Should find CalculateSum function"
        assert "IsValidAge" in symbol_names, "Should find IsValidAge function"
        assert "LogMessage" in symbol_names, "Should find LogMessage sub"
        assert "FormatName" in symbol_names, "Should find FormatName function"

    @pytest.mark.parametrize("language_server", [Language.VB], indirect=True)
    def test_vb_type_symbols(self, language_server: SolidLanguageServer) -> None:
        """Test that Type definitions are detected."""
        all_symbols, _root_symbols = language_server.request_document_symbols("main.bas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        assert "UserInfo" in symbol_names, "Should find UserInfo type"
        assert "StatusCode" in symbol_names, "Should find StatusCode enum"
