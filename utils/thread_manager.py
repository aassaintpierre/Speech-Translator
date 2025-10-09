import threading
import logging
from typing import List

logger = logging.getLogger(__name__)


class ThreadManager:
    """Manages multiple threads for the pipeline components"""
    
    def __init__(self, handlers: List):
        self.handlers = handlers
        self.threads = []
    
    def start(self):
        """Start all handler threads"""
        logger.info("Starting all pipeline threads...")
        for handler in self.handlers:
            thread = threading.Thread(target=handler.run, daemon=True)
            thread.start()
            self.threads.append(thread)
            logger.debug(f"Started thread for {handler.__class__.__name__}")
        
        # Wait for all threads to complete
        for thread in self.threads:
            thread.join()
    
    def stop(self):
        """Stop all handler threads"""
        logger.info("Stopping all pipeline threads...")
        for handler in self.handlers:
            handler.stop_event.set()
            # Send END signal to input queue to avoid deadlock
            handler.queue_in.put(b"END")
        
        # Wait for threads to finish
        for thread in self.threads:
            thread.join(timeout=5.0)
        
        logger.info("All pipeline threads stopped")

