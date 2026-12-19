"""Without LangChain installed, importing the middleware fails with an install hint, and nothing else breaks."""

import subprocess
import sys

HIDE_LANGCHAIN = """
import sys
sys.modules["langchain.agents.middleware"] = None  # what Python records for a module that cannot be imported
import raivana, raivana.authzen  # the rest of the package does not need LangChain
try:
    import raivana.langchain_middleware
except ImportError as e:
    print(e)
"""


def test_import_without_langchain_names_the_extra():
    out = subprocess.run([sys.executable, "-c", HIDE_LANGCHAIN], capture_output=True, text=True, check=True)
    assert out.stdout.strip() == 'The LangChain middleware needs LangChain 1.x: pip install "raivana[langchain]"'
