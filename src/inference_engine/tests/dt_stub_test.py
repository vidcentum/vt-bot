from queue import Queue
import threading
import logging
import time
import sys
import os
# importing the vt_inference_engine and config files using relative paths
current_dir = os.getcwd()
relative_path = os.path.join(current_dir, "../../../")
sys.path.append(relative_path)
from src.inference_engine.vt_inference_engine import VtInferenceEngine
from config.settings import Config

# initailising the logger
logger_ = logging.getLogger('vtBotLogger')

# creating the queues and putting them into the queue_collections dictionary
vt_zulip_driver_queue_ = Queue()
vt_context_miner_queue_ = Queue()
vt_inference_engine_queue_ = Queue()
queue_collection = {Config['VtZulipDriverStr']: vt_zulip_driver_queue_,
                    Config['VtContextMinerStr']: vt_context_miner_queue_,
                    Config['VtInferenceEngineStr']: vt_inference_engine_queue_}


# Function for the thread to target, this will not run infinitely, only to see if the transfer between threads is taking place
def vt_inference_engine_thread_fn():
        inference_engine = VtInferenceEngine(queue_collection, logger_)
        logger_.info('Starting Vt Inference Engine')
        inference_engine.run()



vt_inference_engine_thread_ = threading.Thread(target=vt_inference_engine_thread_fn)
vt_inference_engine_thread_.start()

# using the main thread to send a dummy input to the stub and checking if that dummy input reaches the Zulip Driver queue
time.sleep(2)
dummy_input = "hello!"
vt_inference_engine_queue_.put(dummy_input)
if (vt_zulip_driver_queue_.get(timeout=2) == dummy_input):
    # if the zulip driver queue gets the dummy input then the test was successful because we aren't doing any processing for now
    print("Stub is working!")
else:
    # a timeout of 2 seconds has been given to the get function in the if statement, this means that if the dummy innput doesn't reach the zulip driver within those 2 seconds then the stub has failed
    print("Stub failed!")

# ending the test by joining the thread
vt_inference_engine_thread_.join()