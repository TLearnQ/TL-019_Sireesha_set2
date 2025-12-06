import logging

logging.basicConfig(filename="audit.log", level=logging.INFO, filemode="w")

entries = ["INFO: Connection successful", "ERROR: Timeout", "INFO: Retry"]

processed, failed = 0, 0
for e in entries:
    try:
        if "ERROR" in e or "WARNING" in e:
            logging.info(e)
        processed += 1
    except Exception as ex:
        logging.error(f"Failed to process '{e}': {ex}")
        failed += 1

print(f"Processed: {processed}, Failed: {failed}")