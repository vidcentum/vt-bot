from src.inference_engine.vt_inference_engine import VtInferenceEngine
from queue import Queue
import threading
import logging
import time

logger_ = logging.getLogger('vtBotLogger')

# creating the queues and putting them into the queue_collections dictionary
vt_zulip_driver_queue_ = Queue()
vt_context_miner_queue_ = Queue()
vt_inference_engine_queue_ = Queue()
queue_collection = {'VtZulipDriver': vt_zulip_driver_queue_,
                    'VtContextMiner': vt_context_miner_queue_,
                    'DtStub': vt_inference_engine_queue_}


# Function for the thread to target
def vt_inference_engine_thread_fn():
    while True:
        inference_engine = VtInferenceEngine(queue_collection, logger_)
        logger_.info('Starting Vt Inference Engine')
        inference_engine.run()
        logger_.error('Vt Inference Engine restarted')
        time.sleep(3)



vt_inference_engine_thread_ = threading.Thread(target=vt_inference_engine_thread_fn)
vt_inference_engine_thread_.start()

time.sleep(2)
vt_inference_engine_queue_.put("hello")
print(vt_zulip_driver_queue_.get())