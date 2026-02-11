"""Debug script to identify import blocking."""
import json
import time

LOG_PATH = "/Users/lee/Desktop/euijin/workspace/japanese_project/japanese-learning-api/debug.log"

def log(hyp: str, loc: str, msg: str, data: dict = None):
    """Write debug log entry."""
    entry = {"hypothesisId": hyp, "location": loc, "message": msg, "data": data or {}, "timestamp": int(time.time() * 1000)}
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")

# #region agent log
log("A", "debug_import.py:start", "Script started")
# #endregion

# #region agent log
log("B", "debug_import.py:stdlib", "Testing stdlib imports")
# #endregion
import sys
import io
# #region agent log
log("B", "debug_import.py:stdlib_done", "stdlib imports done")
# #endregion

# #region agent log
log("B", "debug_import.py:pydub", "Testing pydub import")
# #endregion
from pydub import AudioSegment
# #region agent log
log("B", "debug_import.py:pydub_done", "pydub import done")
# #endregion

# #region agent log
log("B", "debug_import.py:fugashi", "Testing fugashi import")
# #endregion
import fugashi
# #region agent log
log("B", "debug_import.py:fugashi_done", "fugashi import done (no Tagger init)")
# #endregion

# google-genai는 이제 lazy import되므로 여기서 테스트하지 않음
# #region agent log
log("B", "debug_import.py:genai_skipped", "Skipping google-genai direct import (now lazy)")
# #endregion

# #region agent log
log("E", "debug_import.py:structlog", "Testing structlog import")
# #endregion
import structlog
# #region agent log
log("E", "debug_import.py:structlog_done", "structlog import done")
# #endregion

# #region agent log
log("D", "debug_import.py:app_models", "Testing app.models import")
# #endregion
from app.models import ExpressionCreate
# #region agent log
log("D", "debug_import.py:app_models_done", "app.models import done")
# #endregion

# #region agent log
log("C", "debug_import.py:app_utils", "Testing app.utils import")
# #endregion
from app.utils import AudioChunk
# #region agent log
log("C", "debug_import.py:app_utils_done", "app.utils import done")
# #endregion

# supabase도 이제 lazy import되므로 여기서 테스트하지 않음
# #region agent log
log("F", "debug_import.py:supabase_skipped", "Skipping supabase direct import (now lazy)")
# #endregion

# app.core.config 전에 app.services 먼저 테스트 (container.py가 이걸 import함)
# #region agent log
log("G", "debug_import.py:app_services_interfaces", "Testing app.services.interfaces import")
# #endregion
from app.services.interfaces import STTService
# #region agent log
log("G", "debug_import.py:app_services_interfaces_done", "app.services.interfaces import done")
# #endregion

# #region agent log
log("G", "debug_import.py:app_services_impl", "Testing app.services.implementations import")
# #endregion
from app.services.implementations import GeminiSTTService
# #region agent log
log("G", "debug_import.py:app_services_impl_done", "app.services.implementations import done")
# #endregion

# #region agent log
log("C", "debug_import.py:app_core_config", "Testing app.core.config import")
# #endregion
from app.core.config import get_settings
# #region agent log
log("C", "debug_import.py:app_core_config_done", "app.core.config import done")
# #endregion

# #region agent log
log("C", "debug_import.py:app_main", "Testing app.main import")
# #endregion
from app.main import app
# #region agent log
log("C", "debug_import.py:app_main_done", "app.main import done - SUCCESS!")
# #endregion

print("All imports successful!")
