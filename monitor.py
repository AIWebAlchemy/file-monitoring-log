import time
import os
import logging
from watchdog.observers import Observer 
from watchdog.events import FileSystemEventHandler 

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/file_activity.log",
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

class FileActivityHandler(FileSystemEventHandler):

    def on_created(self,event):
        if not event.is_directory:
            logging.info(f"FILE_CREATED | {event.src_path}")

    def on_modified(self, event):
        if not event.is_directory:
            logging.info(f"FILE_MODIFIED | {event.src_path}")

    def on_moved(self,event):
        if not event.is_directory:
            logging.info(f"file_MOVED | {event.src_path} -> {event.dest_path}")

    def on_deleted(self,event):
        if not event.is_directory:
            logging.info(f"FILE_DELETED | {event.src_path}")


if __name__ == "__main__":
    path_to_watch = "monitored_folder"

    if not os.path.exists(path_to_watch):
        os.makedirs(path_to_watch)

    Observer = Observer()
    Observer.schedule(FileActivityHandler(),path =path_to_watch,recursive=True)
    Observer.start()

    print("Monitoring started. Modify files in 'monitored_folder'. ctrl+c to stop.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        Observer.stop()

    Observer.join()