import logging
import sys
import threading
import time
from queue import Queue
import os

os.environ['PYTHONPATH'] = '../context_miner'
import context_miner

logger_ = logging.getLogger('vtBotLogger')

# creating the queues and putting them into the queue_collections dictionary
vt_zulip_driver_queue_ = Queue()
vt_context_miner_queue_ = Queue()
vt_inference_engine_queue_ = Queue()
queue_collection = {'VtZulipDriver': vt_zulip_driver_queue_,
                    'VtContextMiner': vt_context_miner_queue_,
                    'VtInferenceEngine': vt_inference_engine_queue_}


# Function for the thread to target, this will not run infinitely, only to see if the transfer between threads is taking place
def vt_context_miner_thread_fn():
    vt_context_miner = VtContextMiner(queue_collection, logger_)
    logger_.info('starting context miner')
    vt_context_miner.run()
    time.sleep(3)

vt_context_miner_thread_ = threading.Thread(target=vt_context_miner_thread_fn)

dummy_input = "hello"

#Simulating the zulip driver thread which gets the message from zulip server and posts it to the context miner queue
vt_context_miner_queue_.put(dummy_input)

vt_context_miner_thread_.start()

#Sleeping for 3 seconds until the context miner thread completes its execution
time.sleep(3)

if (vt_inference_engine_queue_.get == dummy_input):
    # if the inference engine queue gets the dummy input then the test was successful
    print("Context Miner thread is working!")

else:
    print("Context miner failed.")
