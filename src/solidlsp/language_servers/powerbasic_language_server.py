"""
Provides PowerBASIC (PBCC 4-6) specific instantiation of the LanguageServer class using pbcc-lsp.
Handles PowerBASIC Console Compiler source (.bas, .bi, .inc) files.
"""

import logging
import os
import pathlib
import shutil
import threading

from solidlsp.language_servers.common import RuntimeDependency, RuntimeDependencyCollection
from solidlsp.ls import (
    DocumentSymbols,
    LanguageServerDependencyProvider,
    LanguageServerDependencyProviderSinglePath,
    LSPFileBuffer,
    SolidLanguageServer,
)
from solidlsp.ls_config import LanguageServerConfig
from solidlsp.lsp_protocol_handler.lsp_types import InitializeParams
from solidlsp.settings import SolidLSPSettings

log = logging.getLogger(__name__)


class PowerBasicLanguageServer(SolidLanguageServer):
    """
    PowerBASIC Console Compiler language server using pbcc-lsp (Python + pygls).
    Supports PBCC 4 through 6 codebases.
    """

    def __init__(self, config: LanguageServerConfig, repository_root_path: str, solidlsp_settings: SolidLSPSettings):
        super().__init__(
            config,
            repository_root_path,
            None,
            "powerbasic",
            solidlsp_settings,
        )
        self.server_ready = threading.Event()

    def _create_dependency_provider(self) -> LanguageServerDependencyProvider:
        return self.DependencyProvider(self._custom_settings, self._ls_resources_dir)

    class DependencyProvider(LanguageServerDependencyProviderSinglePath):
        def _get_or_install_core_dependency(self) -> str:
            """
            Find the pbcc-lsp executable. It should already be installed via pip.
            """
            pbcc_lsp_path = shutil.which("pbcc-lsp")
            if pbcc_lsp_path is None:
                raise FileNotFoundError(
                    "pbcc-lsp executable not found on PATH. "
                    "Install it with: pip install pbcc-lsp (or pip install -e path/to/PBCC_LSP)"
                )
            return pbcc_lsp_path

        def _create_launch_command(self, core_path: str) -> list[str]:
            return [core_path, "--stdio"]

    @staticmethod
    def _get_initialize_params(repository_absolute_path: str) -> InitializeParams:
        """
        Returns the initialize params for the PowerBASIC Language Server.
        """
        root_uri = pathlib.Path(repository_absolute_path).as_uri()
        initialize_params = {
            "locale": "en",
            "capabilities": {
                "textDocument": {
                    "synchronization": {"didSave": True, "dynamicRegistration": True},
                    "completion": {"dynamicRegistration": True, "completionItem": {"snippetSupport": False}},
                    "definition": {"dynamicRegistration": True},
                    "documentSymbol": {
                        "dynamicRegistration": True,
                        "hierarchicalDocumentSymbolSupport": True,
                        "symbolKind": {"valueSet": list(range(1, 27))},
                    },
                    "hover": {"dynamicRegistration": True, "contentFormat": ["markdown", "plaintext"]},
                },
                "workspace": {
                    "workspaceFolders": True,
                    "didChangeConfiguration": {"dynamicRegistration": True},
                },
            },
            "processId": os.getpid(),
            "rootPath": repository_absolute_path,
            "rootUri": root_uri,
            "workspaceFolders": [
                {
                    "uri": root_uri,
                    "name": os.path.basename(repository_absolute_path),
                }
            ],
        }
        return initialize_params  # type: ignore

    def _start_server(self) -> None:
        """
        Starts the PowerBASIC Language Server, sends initialize, and waits for readiness.
        """

        def do_nothing(params: dict) -> None:
            return

        def window_log_message(msg: dict) -> None:
            log.info(f"LSP: window/logMessage: {msg}")
            self.server_ready.set()

        self.server.on_notification("window/logMessage", window_log_message)
        self.server.on_notification("$/progress", do_nothing)
        self.server.on_notification("textDocument/publishDiagnostics", do_nothing)

        log.info("Starting PowerBASIC language server process")
        self.server.start()
        initialize_params = self._get_initialize_params(self.repository_root_path)

        log.info("Sending initialize request to PowerBASIC language server")
        init_response = self.server.send.initialize(initialize_params)
        log.debug(f"Received initialize response from PowerBASIC server: {init_response}")

        # Verify basic capabilities
        # textDocumentSync can be an int (1=Full, 2=Incremental) or an object with a "change" key
        sync = init_response["capabilities"]["textDocumentSync"]
        if isinstance(sync, dict):
            sync = sync.get("change", 0)
        assert sync in [1, 2], f"Unexpected textDocumentSync value: {sync}"

        self.server.notify.initialized({})

        # Wait briefly for server readiness
        log.info("Waiting for PowerBASIC language server to be ready...")
        if not self.server_ready.wait(timeout=3.0):
            log.info("Timeout waiting for PowerBASIC server ready signal, proceeding anyway")
            self.server_ready.set()
        else:
            log.info("PowerBASIC server initialization complete")

    def _get_language_id_for_file(self, relative_file_path: str) -> str:
        """Return 'powerbasic' for all PowerBASIC file types."""
        return "powerbasic"
