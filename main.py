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

import os
import logging
import queue
import threading
import time
from threading import Lock
from logging.config import fileConfig as vtLogCfg
from src.ui_connectors.tests.vt_zulip import message_handlers as zmc
from src.context_miner.context_miner import VtContextMiner
from src.inference_engine.vt_inference_engine import VtInferenceEngine
from src.ui_connectors.tests.vt_zulip.message_handlers import VtZulipDriver

# Log file ../logs
app_root_ = os.path.dirname(os.path.abspath(__file__))
log_dir_ = os.path.join(app_root_, './logs')

# Check if Log dir exists. If not create it.
if not os.path.exists(log_dir_):
    os.mkdir(log_dir_)

# Load logging configuration from logging.conf
vtLogCfg(app_root_ + '/config/logging.conf')

# Instantiate Bot Logger
logger_ = logging.getLogger('vtBotLogger')

# Create thread for vt_zulip_driver
vt_zulip_driver_thread_ = None
vt_zulip_driver_thread_lock_ = Lock()

# Create thread for vt_context_miner
vt_context_miner_thread_ = None
vt_context_miner_thread_lock_ = Lock()

# Create thread for inference_engine
vt_inference_engine_thread_ = None
vt_inference_engine_thread_lock_ = Lock()

# Create thread for z_responder
z_responder_thread_ = None
z_responder_thread_lock_ = Lock()

# Queue for vt zulip driver
vt_zulip_driver_queue_ = queue.Queue()

# Queue for context miner
vt_context_miner_queue_ = queue.Queue()

# Queue for inference_engine
vt_inference_engine_queue_ = queue.Queue()

# Queue for z_responder
z_responder_queue_ = queue.Queue()

# Define queue_collection dictionary
queue_collection = {'VtZulipDriver': vt_zulip_driver_queue_,
                    'VtContextMiner': vt_context_miner_queue_,
                    'VtInferenceEngine': vt_inference_engine_queue_,
                    'VtZResponder': z_responder_queue_}


# Define zulip driver thread function
def vt_zulip_driver_thread_fn():
    while True:
        vt_zulip_driver = VtZulipDriver(queue_collection, logger_)
        logger_.info('Starting Vt Zulip Driver')
        vt_zulip_driver.run()
        logger_.error('Vt Zulip Driver restarted')
        time.sleep(3)


# Define the context miner thread function
def vt_context_miner_thread_fn():
    while True:
        vt_context_miner = VtContextMiner(queue_collection, logger_)
        logger_.info('Starting Vt Context Miner')
        vt_context_miner.run()
        logger_.error('Vt Context Miner restarted')
        time.sleep(3)

# Define the inference engine thread function
def vt_inference_engine_thread_fn():
    while True:
        inference_engine = VtInferenceEngine(queue_collection, logger_)
        logger_.info('Starting Vt Inference Engine')
        inference_engine.run()
        logger_.error('Vt Inference Engine restarted')
        time.sleep(3)


#Define zulip responder thread function
# def z_responder_thread_fn():
#     while True:
#         z_responder = VtZulipDriver(queue_collection, logger_)
#         logger_.info('Starting Zulip Responder')
#         z_responder.run()
#         logger_.error('Zulip Responder restarted')
#         time.sleep(3)


# Start the zulip driver thread
with vt_zulip_driver_thread_lock_:
    if vt_zulip_driver_thread_ is None:
        vt_zulip_driver_thread_ = threading.Thread(target=vt_zulip_driver_thread_fn)
        vt_zulip_driver_thread_.start()

# Start the context miner thread
with vt_context_miner_thread_lock_:
    if vt_context_miner_thread_ is None:
        vt_context_miner_thread_ = threading.Thread(target=vt_context_miner_thread_fn)
        vt_context_miner_thread_.start()

# Start inference engine thread
with vt_inference_engine_thread_lock_:
    if vt_inference_engine_thread_ is None:
        vt_inference_engine_thread_ = threading.Thread(target=vt_inference_engine_thread_fn)
        vt_inference_engine_thread_.start()
#
# # Start zulip responder thread
# with z_responder_thread_lock_:
#     if z_responder_thread_ is None:
#         z_responder_thread_ = threading.Thread(target=z_responder_thread_fn)
#         z_responder_thread_.start()

# Join the zulip driver thread
with vt_zulip_driver_thread_lock_:
    if vt_zulip_driver_thread_ is not None:
        vt_zulip_driver_thread_.join()

# Join the context miner thread
with vt_context_miner_thread_lock_:
    if vt_context_miner_thread_ is not None:
        vt_context_miner_thread_.join()

# Join the inference engine thread
with vt_inference_engine_thread_lock_:
    if vt_inference_engine_thread_ is not None:
        vt_inference_engine_thread_.join()

# # Join the zulip responder thread
# with z_responder_thread_lock_:
#     if z_responder_thread_ is not None:
#         z_responder_thread_.join()
        
def test_z_handlers():
    zmc.create_zulip_client()
    logger_.info('Init completed.')


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    test_z_handlers()
