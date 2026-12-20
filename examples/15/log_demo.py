import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logging.info("Sending a prompt of %d characters", 120)
logging.warning("Rate limited, retrying")
logging.debug("Hidden: the level is INFO, so DEBUG lines are skipped")
print("Something went wrong", file=sys.stderr)
