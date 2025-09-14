import json
import logging
import os
from datetime import datetime, timezone


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logger.setLevel(level)

    handler = logging.StreamHandler()
    fmt = os.environ.get("LAMBDA_RUNTIME_DIR")

    if fmt:
        # lambda: simple json lines
        def _emit(record: logging.LogRecord):
            payload = {
                "ts": datetime.now(timezone.utc).isoformat(),
                "level": record.levelname,
                "logger": name,
                "msg": record.getMessage(),
            }
            handler.stream.write(json.dumps(payload) + "\n")

        handler.emit = _emit  # type: ignore[attr-defined]
    else:
        # local: readable text
        formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
        handler.setFormatter(formatter)

    logger.addHandler(handler)
    logger.propagate = False
    return logger
