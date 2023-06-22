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
import sched
import time
from src.ui_connectors.vt_zulip.message_handlers import get_all_messages

class VtZulipDriver:

    def __init__(self,queue_collection, logger):
        self.logger_ = logger
        self.zulip_driver_queue = queue_collection['VtZulipDriver']
        self.context_miner_queue = queue_collection['VtContextMiner']
        self.scheduler = sched.scheduler(time.time, time.sleep)

        # Start the periodic timer for fetching messages
        self.time_handler()

    def time_handler(self):

        self.run()

        # Schedule the next message fetch after 5 minutes
        self.scheduler.enter(300, 1, self.time_handler)

        # Run the scheduler
        self.scheduler.run()

    def run(self):
        # Get message from zulip
        messages = get_all_messages()

        # Pass messages to the context miner queue
        for message in messages:
            self.context_miner_queue.put(message)
