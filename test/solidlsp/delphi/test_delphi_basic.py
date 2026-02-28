"""
Basic integration tests for the Delphi language server functionality.

These tests validate the functionality of the language server APIs
like request_document_symbols using the Delphi test repository.
"""

import pytest

from solidlsp import SolidLanguageServer
from solidlsp.ls_config import Language


@pytest.mark.delphi
class TestDelphiLanguageServerBasics:
    """Test basic functionality of the Delphi language server."""

    @pytest.mark.parametrize("language_server", [Language.DELPHI], indirect=True)
    def test_delphi_language_server_initialization(self, language_server: SolidLanguageServer) -> None:
        """Test that Delphi language server can be initialized successfully."""
        assert language_server is not None
        assert language_server.language == Language.DELPHI

    @pytest.mark.parametrize("language_server", [Language.DELPHI], indirect=True)
    def test_delphi_request_document_symbols_main(self, language_server: SolidLanguageServer) -> None:
        """Test request_document_symbols for main.pas."""
        all_symbols, _root_symbols = language_server.request_document_symbols("main.pas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        # Should detect classes
        assert "TUser" in symbol_names, "Should find TUser class"
        assert "TUserManager" in symbol_names, "Should find TUserManager class"

        # Should detect standalone functions
        assert "CalculateSum" in symbol_names, "Should find CalculateSum function"
        assert "PrintMessage" in symbol_names, "Should find PrintMessage procedure"

    @pytest.mark.parametrize("language_server", [Language.DELPHI], indirect=True)
    def test_delphi_request_document_symbols_helper(self, language_server: SolidLanguageServer) -> None:
        """Test request_document_symbols for lib/helper.pas."""
        all_symbols, _root_symbols = language_server.request_document_symbols("lib/helper.pas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        assert "THelper" in symbol_names, "Should find THelper class"
        assert "GetHelperMessage" in symbol_names, "Should find GetHelperMessage function"
        assert "MultiplyNumbers" in symbol_names, "Should find MultiplyNumbers function"
        assert "LogMessage" in symbol_names, "Should find LogMessage procedure"

    @pytest.mark.parametrize("language_server", [Language.DELPHI], indirect=True)
    def test_delphi_class_methods(self, language_server: SolidLanguageServer) -> None:
        """Test that class methods are detected within classes."""
        all_symbols, _root_symbols = language_server.request_document_symbols("main.pas").get_all_symbols_and_roots()

        symbol_names = [symbol["name"] for symbol in all_symbols]

        # TUser methods
        assert "GetInfo" in symbol_names, "Should find TUser.GetInfo method"
        assert "UpdateAge" in symbol_names, "Should find TUser.UpdateAge method"

        # TUserManager methods
        assert "AddUser" in symbol_names, "Should find TUserManager.AddUser method"
        assert "FindUserByName" in symbol_names, "Should find TUserManager.FindUserByName method"
