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
import logging

class VtInferenceEngine():

    def __init__(self, queue_collection: dict[str, Queue], logger):
        self.logger_ = logger
        
        # this Queue object will be receiving context from the Context Miner
        self.VtInferenceEngine_Q_: Queue = queue_collection['VtInferenceEngine']

        # this Queue object will be used to send objects to the Zulip Driver
        self.VtZulipDriver_Q_: Queue = queue_collection['VtZulipDriver']

    def run(self):

        # checking if the queues have been initialised
        if (self.VtInferenceEngine_Q_==None or self.VtZulipDriver_Q_==None):
            # TODO handle exception for uninitialised queues
            return

        while True:
            context = self.VtInferenceEngine_Q_.get()

            # closing the stub if recieved "quit"
            if (context == "quit"):
                break

            # TODO logging
            # some processing happens here
            self.VtZulipDriver_Q_.put(context)