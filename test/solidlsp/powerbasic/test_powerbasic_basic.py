"""
Basic integration tests for the PowerBASIC language server functionality.

These tests validate the functionality of the language server APIs
like request_document_symbols using the PowerBASIC test repository.
"""

import pytest

from solidlsp import SolidLanguageServer
from solidlsp.ls_config import Language


@pytest.mark.powerbasic
class TestPowerBasicLanguageServerBasics:
    """Test basic functionality of the PowerBASIC language server."""

    @pytest.mark.parametrize("language_server", [Language.POWERBASIC], indirect=True)
    def test_powerbasic_language_server_initialization(self, language_server: SolidLanguageServer) -> None:
        """Test that PowerBASIC language server can be initialized successfully."""
        assert language_server is not None
        assert language_server.language == Language.POWERBASIC

    @pytest.mark.parametrize("language_server", [Language.POWERBASIC], indirect=True)
    def test_powerbasic_request_document_symbols_main(self, language_server: SolidLanguageServer) -> None:
        """Test request_document_symbols for main.bas."""
        all_symbols, _root_symbols = language_server.request_document_symbols("main.bas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        # Should detect SUBs and FUNCTIONs
        assert "ProcessItem" in symbol_names, "Should find ProcessItem sub"
        assert "FormatCurrency" in symbol_names, "Should find FormatCurrency function"
        assert "PrintReport" in symbol_names, "Should find PrintReport sub"
        assert "PBMAIN" in symbol_names, "Should find PBMAIN function"

    @pytest.mark.parametrize("language_server", [Language.POWERBASIC], indirect=True)
    def test_powerbasic_request_document_symbols_helper(self, language_server: SolidLanguageServer) -> None:
        """Test request_document_symbols for helper.bi."""
        all_symbols, _root_symbols = language_server.request_document_symbols("helper.bi").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        assert "StringRepeat" in symbol_names, "Should find StringRepeat function"
        assert "IsPositive" in symbol_names, "Should find IsPositive function"
        assert "LogMessage" in symbol_names, "Should find LogMessage sub"
        assert "MaxValue" in symbol_names, "Should find MaxValue function"

    @pytest.mark.parametrize("language_server", [Language.POWERBASIC], indirect=True)
    def test_powerbasic_type_symbols(self, language_server: SolidLanguageServer) -> None:
        """Test that TYPE and UNION definitions are detected."""
        all_symbols, _root_symbols = language_server.request_document_symbols("main.bas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        assert "ItemInfo" in symbol_names, "Should find ItemInfo type"
        assert "ValueUnion" in symbol_names, "Should find ValueUnion union"
