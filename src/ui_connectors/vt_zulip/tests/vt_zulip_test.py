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
import logging
import sys
import threading
import time
from queue import Queue
import os
from src.ui_connectors.vt_zulip.message_handlers import VtZulipDriver

os.environ['PYTHONPATH'] = '../vt_zulip'

logger_ = logging.getLogger('vtBotLogger')

# creating the queues and putting them into the queue_collections dictionary
vt_zulip_driver_queue_ = Queue()
vt_context_miner_queue_ = Queue()
vt_inference_engine_queue_ = Queue()
queue_collection = {'VtZulipDriver': vt_zulip_driver_queue_,
                    'VtContextMiner': vt_context_miner_queue_,
                    'VtInferenceEngine': vt_inference_engine_queue_}


# Function for the thread to target, this will not run infinitely, only to see if the transfer between threads
# is taking place
def vt_zulip_driver_thread_fn():
    vt_zulip_driver = VtZulipDriver(queue_collection, logger_)
    logger_.info('Starting Vt Zulip Driver')
    vt_zulip_driver.run()


vt_zulip_driver_thread_ = threading.Thread(target=vt_zulip_driver_thread_fn)
vt_zulip_driver_thread_.start()

# Simulating the zulip driver thread which gets the message from zulip server and posts it to the context miner queue
dummy_input = VtZulipDriver.get_all_messages(0)

vt_context_miner_queue_.put_nowait(dummy_input)

# Sleeping for 3 seconds until the context miner thread completes its execution
time.sleep(3)

if vt_context_miner_queue_.get == dummy_input:
    # if the context miner queue gets the dummy input then the test was successful
    logger_.info("Context Miner thread is working!")

else:
    logger_.error("Context miner failed.")
