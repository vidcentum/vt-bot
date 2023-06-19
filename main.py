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
import subprocess
from threading import Lock
from logging.config import fileConfig as vtLogCfg
from src.ui_connectors.vt_zulip import message_handlers as zmc
from src.ui_connectors.vt_zulip.message_handlers import VtZulipDriver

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

# Create thread for vt_dt
vt_dt_thread_ = None
vt_dt_thread_lock_ = Lock()

get_all_messages_queue_ = queue.Queue


def test_z_handlers():
    zmc.create_zulip_client()
    logger_.info('Init completed.')


def vt_zulip_driver_thread_fn():
    while True:
        vt_zulip_driver = VtZulipDriver(get_all_messages_queue_, logger_)
        logger_.info('Starting Vt Zulip Driver.')
        vt_zulip_driver.get_all_messages()
        logger_.error('Vt Zulip Driver restarted.')
        time.sleep(300)


with vt_zulip_driver_thread_lock_:
    if vt_zulip_driver_thread_ is None:
        vt_zulip_driver_thread_ = threading.Thread(target=vt_zulip_driver_thread_fn())
        vt_zulip_driver_thread_.start()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    test_z_handlers()
    vt_zulip_driver_thread_fn()
