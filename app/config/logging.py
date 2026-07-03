import logging

# 5000 users
# ↓
# One request failed
# ↓
# Need to know why
# Logs provide the evidence you need to debug and monitor the application.

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger=logging.getLogger(__name__)