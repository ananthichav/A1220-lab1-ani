# shim so "import gpt" loads the instructor mock inside the package
from receipt_app.gpt_mock import *   # re-export everything from the mock
