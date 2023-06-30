"""
# /*==========================LICENSE NOTICE==========================*/
# /*
# * Copyright (c) 2023 Vidcentum. India.
# * License: MIT. Refer to LICENSE file of the software package.
# * Email: support@vidcentum.com
# * Website: https://vidcentum.com
# */
# /* MIT License
#
#  Copyright (c) 2023 Vidcentum
#
#  Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
#
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.

#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.
# */
# /*========================END LICENSE NOTICE========================*/
"""


from queue import Queue
import threading
import logging
import time
import sys
sys.path.append('/home/garth/WSL_files/PS/vt-bot/src/inference_engine')
from vt_inference_engine import VtInferenceEngine

logger_ = logging.getLogger('vtBotLogger')

# creating the queues and putting them into the queue_collections dictionary
vt_zulip_driver_queue_ = Queue()
vt_context_miner_queue_ = Queue()
vt_inference_engine_queue_ = Queue()
queue_collection = {'VtZulipDriver': vt_zulip_driver_queue_,
                    'VtContextMiner': vt_context_miner_queue_,
                    'VtInferenceEngine': vt_inference_engine_queue_}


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